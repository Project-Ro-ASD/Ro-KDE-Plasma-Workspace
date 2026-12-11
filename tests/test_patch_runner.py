"""The RPM-compatible patch check must never report a failed run as success."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import tarfile
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class PatchRunnerTests(unittest.TestCase):
    def test_missing_patch_is_an_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            for command in ('python3', 'curl', 'tar', 'git'):
                Path(tmp, command).symlink_to(shutil.which(command))
            result = subprocess.run(['/bin/bash', str(ROOT/'tests/check-patches.sh')],
                                    env={'PATH': tmp}, capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('missing required tool: patch', result.stderr)
            self.assertNotIn('all patches apply', result.stdout)

    def test_failed_dry_run_stops_before_success(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)/'repo'
            (repo/'tests').mkdir(parents=True)
            (repo/'.roasd').mkdir()
            (repo/'patches/plasma-workspace').mkdir(parents=True)
            shutil.copy(ROOT/'tests/check-patches.sh', repo/'tests')
            (repo/'patches/plasma-workspace/0001-test.patch').write_text('test patch\n')
            source = Path(tmp)/'plasma-workspace'
            source.mkdir()
            (source/'example').write_text('source\n')
            archive = Path(tmp)/'source.tar.xz'
            with tarfile.open(archive, 'w:xz') as tar:
                tar.add(source, arcname='plasma-workspace')
            (repo/'.roasd/upstreams.json').write_text(json.dumps({'projects': {'plasma-workspace': {
                'tarball': 'unused', 'tarball_sha256': hashlib.sha256(archive.read_bytes()).hexdigest()}}}))
            bin_dir = Path(tmp)/'bin'
            bin_dir.mkdir()
            failing_patch = bin_dir/'patch'
            failing_patch.write_text('#!/bin/sh\nexit 1\n')
            failing_patch.chmod(0o755)
            import os
            env = dict(os.environ, PATH=str(bin_dir)+':'+os.environ['PATH'])
            result = subprocess.run(['bash', str(repo/'tests/check-patches.sh'), str(archive)],
                                    env=env, capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertNotIn('all patches apply', result.stdout)


if __name__ == '__main__':
    unittest.main()
