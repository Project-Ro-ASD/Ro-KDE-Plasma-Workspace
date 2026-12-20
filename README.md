# Ro-KDE-Plasma-Workspace

Ro-ASD'nin **Plasma bildirim uygulaması**. Bugün tek paketi var: `ro-plasma-notifications`. KDE Plasma 6.8.4'un
`plasma-workspace` kaynağındaki `applets/notifications` uygulamasından türetilir ve `org.ro.notifications` adlı ayrı bir
eklenti olarak kurulur. Bildirim arka ucu ve D-Bus arayüzleri KDE'daki gibi kalır; açılır bildirim
penceresi onaylı **N1 · Ro kart**, geçmiş penceresi ise **G2 · Lacivert başlık** görünümünü kullanır.

Fedora'nın `plasma-workspace` paketini değiştirmez; yanına kendi eklentisini kurar.

## Köken ve lisans

Eklenti sıfırdan yazılmadı: KDE Plasma'nın bildirim uygulamasından (GPL-2.0-or-later AND LGPL-2.0-or-later, © KDE
katkıcıları) türetilir. KDE telif ve lisans başlıkları korunur; Ro-ASD değişiklikleri aynı lisansla yayınlanır. Depo
`plasma-workspace` kaynağını içermez; yalnız Ro yamalarını tutar, paket derlenirken kaynak arşivine uygulanır.

## Ne değiştirir?

| Yama | Ne yapar |
|---|---|
| `0001-notifications-ro-plugin-id` | Uygulamayı `org.ro.notifications` kimliğiyle kurar: hedef adı, `metadata.json` içindeki `Id` ve görünen ad (`Ro Notifications`, `Ro Bildirimleri`), QML `import plasma.applet.org.ro.notifications` yolları. Çeviri alanı `plasma_applet_org.kde.plasma.notifications` olarak kalır; Fedora'nın `.mo` çevirileri yüklenmeye devam eder |
| `0002-notifications-ro-popup-design` | Açılır bildirimleri onaylı **N1 · Ro kart** görünümüne geçirir: solda yuvarlatılmış uygulama simgesi kutusu, sağda uygulama adı ve göreli zaman ile ince bir kapat düğmesi, kalın başlık, ikincil renkte gövde, dolgulu birincil eylemli hap düğmeler. Önemli bildirimde simge kutusu `negativeBackgroundColor` ile renklenir; KDE'nin dikey kritik şeridi ve süre çizgisi kaldırılır. Süre davranışı, bildirim arka ucu ve geçmiş görünümü değişmez |
| `0003-notifications-ro-history-g2` | Bildirim geçmişini onaylı **G2 · Lacivert başlık** görünümüne geçirir: üstte takvimle uyumlu lacivert başlık şeridi (Başlık, Rahatsız etme anahtarı, Tümünü temizle hapı ve ayar düğmesi), altında 32 px simge kutulu ve 1 px ayraçlı sıkı liste, uygulama grup başlığı yongaları ve ince 4 px iş ilerleme çubukları |
| `0004-notifications-ro-app-menu` | Her bildirim kartına ve geçmiş satırına küçük bir "…" menüsü ekler: **Bu uygulamayı sessize al** (uygulamanın açılır bildirimlerini durdurur, geçmişte kalırlar) ve **Bildirim ayarları** (o uygulamanın bildirim ayarları sayfasını açar). Sessize alma KDE'nin bildirim ayarlarındaki `ShowPopups` yazımının aynısıdır |
| `0005-notifications-ro-pulse-placement` | Ro Pulse açıkken ve bildirimler için **yalnız Pulse** seçiliyken (`org.ro.Pulse` › `Placement()` → `notifications=pulse`) açılır bildirim balonlarını göstermez; bildirimler geçmişte kalır, sesleri çalmaya devam eder. Pulse yoksa, kapanır ya da çökerse, ya da **yalnız sistem** / **ikisi** seçiliyse balonlar eskisi gibidir. İş (dosya kopyalama) balonları değişmez |

Bildirim arka ucu, D-Bus arayüzleri ve kısayollar değişmez. `X-Plasma-NotificationAreaCategory`
korunur, böylece sistem tepsisi uygulamayı barındırabilir.

## Neden ayrı bir eklenti?

Fedora'nın `plasma-workspace` paketini aynı adla yeniden derlemek Fedora güncellemeleriyle yarışır ve Ro-Repo override
gerektirir. Bunun yerine aynı kaynaktan, Fedora'nınkiyle yan yana durabilen ayrı bir eklenti derlenir. Model:
Ro-KDE-KWin deposunun kullandığı modelin aynısıdır.

## Ro panel bunu nasıl kullanır?

Ro panel bildirim uygulamasını `org.ro.notifications` eklenti kimliğiyle ekler. Uygulama Fedora'nın
`org.kde.plasma.notifications` eklentisinin yanında kurulur; hiçbir Fedora dosyasının üzerine yazmaz. Fedora'nın
`plasma-workspace` paketi ve çevirileri yerinde kalır.

## Bu depo ne değildir?

- KDE Plasma'nın fork'u değildir; KDE kaynak ağacı vendörlenmez.
- Renk şemaları, tema dosyaları ve masaüstü varsayılanları: `Ro-Theme`.
- Qt widget stili: `Ro-Style`.

## Deneme (kurmadan)

Derlenmiş eklenti bir klasöre `plasma/applets/org.ro.notifications.so` olarak konur ve iç içe bir Plasma oturumu
`QT_PLUGIN_PATH` ile başlatılır:

    QT_PLUGIN_PATH=/yol/plugins:/usr/lib64/qt6/plugins plasmashell

## Yapı

```text
.roasd/                     Ro-ASD component metadata
docs/                       Mimari ve yama kaynak notu şablonu
patches/plasma-workspace/   bildirim uygulaması yamaları (her yamanın yanında .md kaynak notu)
patches/plasma-workspace-systemtray/  sistem tepsisi yamaları
patches/plasma-workspace-breeze-components/  kapatma/oturum ekranı ActionButton vurgu yamaları
packaging/fedora/           spec dosyaları, tekil CMakeLists dosyaları ve oturum env betikleri
scripts/, tests/            Doğrulama ve yamaların plasma-workspace arşivine uygulanma testi
```

## Sürüm

Depoda iki paket var; her birinin kendi etiketi, sürüm numarası ve sürüm iş akışı var
(bildirimler: `VERSION` = spec `Version`; tepsi: yalnız `ro-plasma-systemtray.spec` içindeki `Version`):

- `ro-plasma-notifications-vX.Y.Z` → `.github/workflows/release.yml`
- `ro-plasma-systemtray-vX.Y.Z` → `.github/workflows/release-systemtray.yml`
- `ro-plasma-breeze-components-vX.Y.Z` → `.github/workflows/release-breeze-components.yml` (yalnız `ro-plasma-breeze-components.spec` içindeki `Version`)

Her iş akışı RPM'leri, `SHA256SUMS`, `component-artifact-manifest-v1.json` ve attestation'larla bir GitHub sürümü yayınlar.
Ro-Infrastructure hattı bu sürümü alıp imzalar ve `packages.ro-asd.org` dev → beta → stable kanallarına çıkarır
(`config/release.json` içindeki `ro-plasma-notifications` ve `ro-plasma-systemtray` kayıtları).
