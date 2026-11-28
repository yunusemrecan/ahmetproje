# Gizlilik politikası / Privacy policy

Son güncelleme / Last updated: 2026-11-28 · Pyvot 0.3

<details open>
<summary><b>🇹🇷 Türkçe</b></summary>

## Özet

**Pyvot kişisel veri toplamaz ve hiçbir yere göndermez.** Hesap, kayıt, reklam, kullanım istatistiği (telemetri) ya da otomatik hata raporu yoktur. Pyvot'un geliştiricileri, uygulamayı kimin, nasıl kullandığını göremez.

## Pyvot hangi bağlantıları kurar?

Pyvot yalnızca siz bir işlem yaptığınızda internete bağlanır:

| Ne zaman | Nereye | Ne gönderilir |
|---|---|---|
| Paket bilgisi gösterildiğinde, PyPI'de arama yapıldığında | `pypi.org` (Python Software Foundation) | Aranan ya da seçilen paketin adı. Paket listesi (~10 MB) haftada en fazla bir kez indirilir |
| Paket kurma, kaldırma, güncelleme, "güncellemeleri denetle", proje oluşturma, eşitleme | `pypi.org`, `files.pythonhosted.org` (uv ya da pip aracılığıyla) | İndirilecek paketlerin adları ve sürümleri |

Her internet bağlantısında olduğu gibi, bu sunucular IP adresinizi ve isteği yapan programın adını ve sürümünü (ör. `Pyvot/0.3.0`, `uv/0.11`) görür. Bu bilgilerin işlenmesi PyPI'nin kendi politikalarına tabidir: https://policies.python.org/pypi.org/Privacy-Notice/

Bunların dışında Pyvot kendi başına hiçbir sunucuya bağlanmaz. Kod editörü (Monaco) tamamen bilgisayarınızda çalışır ve internete erişmesi kapatılmıştır. Kod denetimi (Ruff) de yereldir.

**Tarayıcıda açılan bağlantılar:** Bazı düğmeler ve bağlantılar varsayılan tarayıcınızda bir sayfa açar. Örnekler: VS Code indirme sayfası, Pyvot'un kaynak kodu, PyPI'deki paket sayfaları, F5 ile başlatılan web projeniz (`127.0.0.1`). Bu sayfalar tarayıcınızın ve ilgili sitenin politikalarına tabidir.

**Çalıştırdığınız kod:** Pyvot'ta çalıştırdığınız projeler ve kurduğunuz paketler kendi davranışlarından sorumludur. Pyvot onların ne yaptığını denetlemez.

## Bilgisayarınızda saklananlar

Pyvot yalnızca kendi çalışması için gereken bilgileri, yalnızca sizin bilgisayarınızda, `%LOCALAPPDATA%\Pyvot` klasöründe tutar:

| Dosya | İçerik |
|---|---|
| `settings.json` | Ayarlarınız: dil, tema, elle eklediğiniz Python yolları, proje klasörü |
| `projects.json` | Proje listesi: klasör yolları, sabitleme, son açılma zamanı |
| `workspaces.json` | Proje pencerelerinde açık dosyalar ve pencere konumu |
| `pyvot.log` | Yalnızca beklenmeyen bir hata olursa: hatanın ayrıntıları. Dosya yolları (dolayısıyla Windows kullanıcı adınız) içerebilir |
| `Cache\pypi-index.txt.gz` | PyPI paket adları listesi (arama için) |

Bu dosyalar hiçbir yere gönderilmez. `pyvot.log` dosyasını bir hata bildirimi için kendiniz paylaşırsanız, içinde dosya yollarınızın bulunabileceğini unutmayın.

**Silmek için:** Ayarlar › Hakkında › "Ayarlar klasörünü aç" ile klasörü açıp silebilirsiniz. Pyvot'u kaldırmak bu klasörü kendiliğinden silmez. Pyvot ile oluşturduğunuz projeler sizin seçtiğiniz klasörlerde durur ve Pyvot kaldırılınca silinmez.

## Çocuklar, değişiklikler, iletişim

Pyvot herhangi bir yaştan kişisel veri toplamaz. Bu politika değişirse güncel hali bu dosyada, değişiklik geçmişi deponun kayıtlarında görünür. Sorularınız için: https://github.com/yunusemrecan/ahmetproje/issues

</details>

<details>
<summary><b>🇬🇧 English</b></summary>

## Summary

**Pyvot does not collect personal data and does not send it anywhere.** There is no account, registration, advertising, usage statistics (telemetry) or automatic crash reporting. Pyvot's developers cannot see who uses the app or how.

## Which connections does Pyvot make?

Pyvot only connects to the internet when you take an action:

| When | Where | What is sent |
|---|---|---|
| Showing package details, searching PyPI | `pypi.org` (Python Software Foundation) | The name of the package you searched for or selected. The package list (~10 MB) is downloaded at most once a week |
| Installing, removing or upgrading packages, "check for updates", creating or syncing projects | `pypi.org`, `files.pythonhosted.org` (through uv or pip) | Names and versions of the packages to download |

As with any internet connection, these servers see your IP address and the name and version of the requesting program (e.g. `Pyvot/0.3.0`, `uv/0.11`). How they process this is governed by PyPI's own policies: https://policies.python.org/pypi.org/Privacy-Notice/

Apart from these, Pyvot does not connect to any server on its own. The code editor (Monaco) runs entirely on your computer and its internet access is disabled. Code checking (Ruff) is local too.

**Links opened in the browser:** Some buttons and links open a page in your default browser. Examples: the VS Code download page, Pyvot's source code, package pages on PyPI, your web project started with F5 (`127.0.0.1`). Those pages are governed by your browser's and the respective site's policies.

**Code you run:** The projects you run in Pyvot and the packages you install are responsible for their own behavior. Pyvot does not control what they do.

## What is stored on your computer

Pyvot keeps only what it needs to work, only on your computer, in the `%LOCALAPPDATA%\Pyvot` folder:

| File | Contents |
|---|---|
| `settings.json` | Your settings: language, theme, Python paths you added, projects folder |
| `projects.json` | Project list: folder paths, pinning, last opened time |
| `workspaces.json` | Open files and window position of project windows |
| `pyvot.log` | Only if an unexpected error occurs: its details. May contain file paths (and therefore your Windows user name) |
| `Cache\pypi-index.txt.gz` | List of PyPI package names (for search) |

These files are never sent anywhere. If you share `pyvot.log` yourself in a bug report, keep in mind it may contain your file paths.

**To delete:** open the folder with Settings › About › "Open settings folder" and delete it. Uninstalling Pyvot does not delete this folder automatically. Projects you create with Pyvot stay in the folders you choose and are not deleted when Pyvot is uninstalled.

## Children, changes, contact

Pyvot does not collect personal data from anyone of any age. If this policy changes, the current version will be in this file and the history in the repository's commits. Questions: https://github.com/yunusemrecan/ahmetproje/issues

</details>
