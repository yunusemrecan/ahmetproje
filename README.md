# Pyvot

**Python sürümlerinizi, paketlerinizi ve projelerinizi tek yerden yönetin.** Windows için masaüstü uygulaması.

> [!NOTE]
> Bu uygulamanın kodu, bir kişinin düz dille verdiği talimatlara göre **yapay zekâ (Anthropic'in Claude modeli)** tarafından yazılmıştır.
>
> *This app's code was written by an AI (Anthropic's Claude), following a person's plain-language instructions.*

## Şu an neler yapabiliyor? (v0.3.0)

**Proje penceresi (Pyvot içinde kod yazma)**
- Proje kendi penceresinde açılır: solda dosya ağacı, ortada sekmeli editör, altta Konsol ve Sorunlar.
- Editör **Monaco**, yani VS Code'un editörü: aynı kısayollar, bul/değiştir, çoklu imleç, kod katlama.
  - Python, JS, HTML, CSS, JSON, TOML, YAML, Markdown dosyaları.
  - `.vscode/settings.json` ayarlarına uyar (sekme genişliği, yazı boyutu, kaydederken biçimlendir).
- **Çalıştır (F5)** `launch.json`'daki ayarı aynen kullanır; VS Code'daki F5 ile aynı şeyi yapar.
  - Konsolda `input()` için yazı yazılabilir.
  - Hata satırlarına tıklayınca dosyanın o satırı açılır.
  - Web projelerinde tarayıcı açılır.
- **Ruff** ile kod denetimi (kaydedince) ve **biçimlendirme** (Shift+Alt+F).
- Önizleme: Markdown, resimler, CSV (tablo), Jupyter defteri (salt okunur).
- Dosya dışarıda (ör. VS Code'da) değişirse kendiliğinden yeniden yüklenir.
- Pencere kapanıp açılınca açık sekmeler geri gelir.

**Projeler**
- Yeni proje sihirbazı: ad ve konum (varsayılan `C:\PyvotProjects`) → şablon → Python sürümü → seçenekler.
- Şablonlar (gruplu):
  - **Temel:** Boş proje, Komut satırı aracı
  - **Veri:** Veri analizi (pandas, matplotlib, Jupyter defteri)
  - **Web:** Web API (FastAPI), Web sitesi (Flask). F5 ile tarayıcı kendiliğinden açılır; örnek pytest testleri içerir.
  - **Masaüstü ve oyun:** Masaüstü uygulaması (PySide6), Oyun (pygame-ce)
- Her projede `pyproject.toml` + `uv.lock` + `.venv`, `.gitignore`, `README.md`, isteğe bağlı Git deposu.
- VS Code dosyaları: doğru Python otomatik seçilir, **F5** ile çalışır (`.vscode/settings.json`, `launch.json`, `tasks.json`, `extensions.json`).
- Proje listesi: sabitleme, arama; **VS Code'da aç**, **Klasörü aç**, **Terminalde aç** (sanal ortam etkin), **Paketleri göster**.
- **Listeden çıkar** (dosyalara dokunmaz) ya da **Çöp kutusuna taşı** (geri alınabilir).
- Var olan klasörü ekleme: `.venv`, `pyproject.toml`, `requirements.txt`, `.git` algılanır; eksikler tamamlanır. Var olan dosyaların üzerine asla yazılmaz.
- **Proje paneli** (sağda):
  - **Özet:** Python sürümü, ortam durumu, `pyproject.toml` / `uv.lock` / `.venv` eşitliği.
  - **Bağımlılıklar:** ana ve geliştirme bağımlılıkları; paket ekle, kaldır, eşitle.
  - **Güncelleme:** istenen sürüm aralığında güncelle, ya da "Büyük sürüme yükselt".
  - **İşlemler:** ortamı onar, Python sürümünü değiştir, `requirements.txt`'den dönüştür ya da ona dışa aktar.

**Python sürümleri**
- Bilgisayardaki tüm Python kurulumlarını otomatik bulur. Arandığı yerler:
  - `py` başlatıcısı
  - Windows kayıt defteri
  - PATH
  - Microsoft Store
  - kurulum klasörleri
  - uv
- Her kurulumun sürümünü, mimarisini, sistem mi sanal ortam mı olduğunu ve varsayılan olup olmadığını gösterir.
- Listede olmayan bir yorumlayıcıyı elle ekleyebilirsiniz.

**Paketler**
- Herhangi bir ortamın paketlerini listeler, filtreler, kurar, kaldırır ve günceller.
- "Güncellemeleri denetle" ile eski paketleri işaretler; tek tıkla hepsini günceller.
- PyPI'de arama yapar (950.000'den fazla paket) ve paket bilgi kartını gösterir: sürümler, lisans, bağımlılıklar, bağlantılar.
- Komut çıktısı canlı akar; uzun süren işlemler durdurulabilir.

**Genel**
- Arka planda [uv](https://github.com/astral-sh/uv) kullanır ve uv uygulamanın içinde gelir. İsterseniz Ayarlar'dan pip'e geçebilirsiniz.
- Türkçe ve İngilizce arayüz; açık, koyu ya da sistemle aynı tema.
- Kısayollar: **Ctrl+1 / 2 / 3 / 4** ile sayfalar arasında geçiş.

## Kurulum

En son test sürümü (**nightly**), `main` dalına yapılan her gönderimden sonra otomatik yayınlanır:

- **[Pyvot-Setup.exe](https://github.com/yunusemrecan/ahmetproje/releases/download/nightly/Pyvot-Setup.exe)**: kurulum sihirbazı. Yönetici izni gerektirmez.
- **[Pyvot-portable.zip](https://github.com/yunusemrecan/ahmetproje/releases/download/nightly/Pyvot-portable.zip)**: kurulumsuz sürüm. Zip'i açıp `Pyvot.exe`'yi çalıştırmanız yeterli.
- Sürüm sayfası ve doğrulama kodları (SHA256): [Releases → nightly](https://github.com/yunusemrecan/ahmetproje/releases/tag/nightly)

Uygulama imzalı olmadığı için Windows SmartScreen ilk açılışta uyarabilir. **Ek bilgi → Yine de çalıştır** ile açabilirsiniz.

Ayarlar `%LOCALAPPDATA%\Pyvot\settings.json` dosyasında tutulur.

## Yol haritası

| Sürüm | İçerik |
|---|---|
| **v0.1** ✅ | Python sürümlerini bulma, paket yönetimi, PyPI arama, Windows kurulum dosyası |
| **v0.2.0** ✅ | Projeler sayfası, yeni proje sihirbazı (Boş, Komut satırı, Veri analizi), VS Code dosyaları, terminal, var olan projeyi ekleme |
| **v0.2.1** ✅ | Proje ayrıntı paneli: bağımlılıklar (ana/geliştirme), eşitleme, ekle/kaldır/güncelle, büyük sürüme yükseltme, ortamı onarma, Python sürümünü değiştirme, requirements.txt dönüştürme/dışa aktarma |
| **v0.2.2** ✅ | Yeni şablonlar: Web API (FastAPI), Web sitesi (Flask), Masaüstü (PySide6), Oyun (pygame-ce); gruplu şablon listesi |
| **v0.3.0** ✅ | Proje penceresi: Monaco editör, dosya ağacı, önizleme, launch.json uyumlu çalıştırma ve konsol, Ruff denetimi ve biçimlendirme |
| v0.4 | Python sürümü kurma/kaldırma (uv ile), `requirements.txt` / `pyproject.toml` içe-dışa aktarma, conda desteği |
| Sonra | Otomatik tamamlama (Pyright), gömülü terminal, Jupyter, uygulama içi güncelleme |

## Geliştirme

```bash
python -m venv .venv
.venv\Scripts\activate          # Linux/macOS: source .venv/bin/activate
pip install -e ".[dev]" uv
python scripts/fetch_monaco.py   # Monaco editörünü indir (bir kez; ~25 MB)
python -m pyvot                  # uygulamayı başlat
pytest                           # testler (-m "not network" ile internetsiz)
```

Windows paketi yerelde şöyle üretilir:

```bash
pip install -r requirements-build.txt
python scripts/fetch_monaco.py
python scripts/write_version_info.py
pyinstaller --noconfirm pyvot.spec
python scripts/bundle_tools.py
iscc /DAppVersion=0.1.0 installer\pyvot.iss   # Inno Setup 6 gerekli
```

### Klasör yapısı

```
src/pyvot/
  core/        Qt kullanmayan iş mantığı: Python keşfi, paketler (uv/pip), PyPI, projeler,
               VS Code dosyaları, terminal, ayarlar
  web/         Monaco editörünün HTML/JS köprüsü (monaco/ klasörü indirilir, git'te yok)
  templates/   proje şablonları ({{name}} ve {{t:anahtar}} yer tutucularıyla)
  ui/          PySide6 arayüzü: sayfalar, arka plan işleri, tema
  i18n.py      Türkçe ve İngilizce metinler
  assets/      simge
tests/         pytest testleri (core + ekransız arayüz testleri)
installer/     Inno Setup betiği ve .ico
scripts/       derleme yardımcıları
```

Yeni bir arayüz metni eklerken onu `i18n.py` içindeki iki dile de ekleyin; testler eksik anahtarı yakalar.

## Lisans / License

**Pyvot — Copyright (C) 2026 Pyvot katkıda bulunanları / Pyvot contributors**

**GPL-3.0-or-later** · [LICENSE](LICENSE) · Kaynak kod / Source code: https://github.com/yunusemrecan/ahmetproje

Pyvot ile birlikte dağıtılan bileşenler / Components distributed with Pyvot:

| Bileşen / Component | Lisans / License | Not / Note |
|---|---|---|
| Python | PSF-2.0 | Python ve içerdiği kütüphaneler / Python and its bundled libraries |
| Qt 6, PySide6, Shiboken6, Qt WebEngine | LGPL-3.0 | `_internal\PySide6` altında ayrı dosyalar / separate files |
| Chromium (Qt WebEngine içinde / inside Qt WebEngine) | BSD-3-Clause + bileşenleri / its components | [Liste / list](https://doc.qt.io/qt-6/qtwebengine-licensing.html) |
| Monaco Editor | MIT | + `ThirdPartyNotices.txt` |
| uv | MIT / Apache-2.0 | |
| Ruff | MIT | |
| packaging | Apache-2.0 / BSD-2-Clause | |
| PyInstaller (başlatıcı / bootloader) | GPL-2.0-or-later + bootloader istisnası / exception | |

**Gizlilik / Privacy:** Pyvot kişisel veri toplamaz / Pyvot collects no personal data — [PRIVACY.md](PRIVACY.md) · **Güvenlik açığı bildirimi / Reporting vulnerabilities:** [SECURITY.md](SECURITY.md)

Tüm lisans metinleri kurulumdaki `THIRD_PARTY_NOTICES.txt` dosyasındadır (uygulamada: **Ayarlar › Hakkında › Üçüncü taraf lisansları**). / All license texts are in `THIRD_PARTY_NOTICES.txt` in the installation (in the app: **Settings › About › Third-party notices**).

<details open>
<summary><b>🇹🇷 Türkçe</b></summary>

**Lisans.** Pyvot, GNU Genel Kamu Lisansı (GNU General Public License) **sürüm 3 ya da (isteğinize göre) daha sonraki herhangi bir sürümü** ile lisanslanmış özgür ve açık kaynaklı bir yazılımdır. Lisansın tam metni [LICENSE](LICENSE) dosyasındadır. Bu bölüm yalnızca bir özettir: hukuken geçerli olan, lisansın İngilizce resmî metnidir. Bu özet hukuki danışmanlık değildir.

**Neler yapabilirsiniz?**
- Pyvot'u kişisel ya da ticari, **her amaçla** ücretsiz kullanabilirsiniz.
- Kaynak kodunu inceleyebilir, **değiştirebilir** ve kendi ihtiyacınıza göre uyarlayabilirsiniz.
- Pyvot'un kopyalarını ve değiştirdiğiniz sürümleri **paylaşabilir**, hatta ücret karşılığında dağıtabilirsiniz.

**Dağıtırsanız uymanız gereken koşullar.** Pyvot'u ya da değiştirdiğiniz bir sürümünü başkalarına verirseniz (internetten paylaşmak, satmak, bir kuruluşun dışına vermek dahil):
- Dağıttığınız sürüm de **aynı lisansla** (GPL-3.0-or-later) dağıtılmalıdır. Kodu kapalı hale getiremez, kullanıcıların haklarını kısıtlayan ek koşullar koyamazsınız.
- Programla birlikte **kaynak kodunu** da vermeli ya da kaynak koda nasıl ulaşılacağını açıkça belirtmelisiniz.
- Telif ve lisans bildirimlerini korumalı; bir sürümü değiştirdiyseniz bunu ve tarihini belirtmelisiniz.
- Bu koşullar yalnızca **dağıtım** için geçerlidir. Pyvot'u kendiniz ya da kuruluşunuz içinde, değiştirerek de kullansanız, başkasına vermedikçe bir yükümlülüğünüz yoktur.

**Garanti yoktur.** Pyvot **"OLDUĞU GİBİ" (AS IS)** sunulur. Yürürlükteki hukukun izin verdiği ölçüde, açık ya da örtük **hiçbir garanti verilmez**; programın belirli bir amaca uygunluğu, hatasız çalışması ya da güvenilirliği taahhüt edilmez. Programın kullanımından doğabilecek her türlü risk kullanana aittir ve yazarlar, veri kaybı dahil hiçbir zarardan **sorumlu tutulamaz** (lisansın 15. ve 16. maddeleri). Önemli projelerinizi düzenli olarak yedeklemeniz ve sürüm kontrolü (Git) kullanmanız önerilir.

**Emredici hukuk saklıdır.** Bu garanti ve sorumluluk reddi, yalnızca yürürlükteki hukukun izin verdiği ölçüde geçerlidir. Türkiye'de 6502 sayılı Tüketicinin Korunması Hakkında Kanun gibi, sözleşmeyle ya da lisansla ortadan kaldırılamayan emredici kurallardan doğan haklarınız (örneğin kast veya ağır kusurdan doğan sorumluluk) bu metinle kısıtlanmaz. Başka ülkelerdeki benzer emredici kurallar için de aynısı geçerlidir.

**Pyvot ile oluşturduğunuz projeler sizindir.** Pyvot'un lisansı, Pyvot'un kendisini kapsar; Pyvot ile yazdığınız kodu ya da oluşturduğunuz projeleri kapsamaz. Ayrıca, lisansın 7. maddesi uyarınca **ek bir izin** olarak: yeni proje sihirbazının şablonlardan ürettiği dosyaları (örneğin `main.py`, `README.md`, `.vscode` ayarları) GPL koşullarına bağlı kalmadan, istediğiniz lisansla ya da hiçbir lisans olmadan kullanabilir, değiştirebilir ve dağıtabilirsiniz (bkz. [licenses/template-exception.txt](licenses/template-exception.txt)).

**Üçüncü taraf bileşenler.** Pyvot, yukarıdaki tabloda listelenen açık kaynak bileşenleri içerir; her biri kendi sahibinin telif hakkı altındadır ve kendi lisansıyla dağıtılır. Qt kütüphaneleri LGPL-3.0 kapsamındadır ve kurulum klasöründe `_internal\PySide6` altında ayrı dosyalar olarak bulunur: bunları, uyumlu ve kendi değiştirdiğiniz ya da derlediğiniz Qt dosyalarıyla değiştirme hakkına sahipsiniz. Qt'nin kaynak kodu https://download.qt.io/official_releases/qt/ ve PySide6'nınki https://code.qt.io/cgit/pyside/pyside-setup.git/ adresindedir.

**Şablonların kurduğu paketler.** Proje şablonlarının kurduğu paketler (pandas, matplotlib, Flask, FastAPI, PySide6, pygame-ce…) Pyvot'un içinde dağıtılmaz; projenizi oluşturduğunuzda doğrudan PyPI'den sizin bilgisayarınıza indirilir ve kendi lisanslarıyla gelir. Bu paketleri kullanan projelerinizi dağıtırken o lisanslara uymak size düşer.

</details>

<details>
<summary><b>🇬🇧 English</b></summary>

**License.** Pyvot is free and open-source software, licensed under the GNU General Public License, **version 3 or (at your option) any later version**. The full text is in the [LICENSE](LICENSE) file. This section is only a summary: the official English text of the license is what is legally binding. This summary is not legal advice.

**What you may do**
- Use Pyvot free of charge for **any purpose**, personal or commercial.
- Study the source code, **modify** it and adapt it to your needs.
- **Share** copies of Pyvot and of your modified versions, including for a fee.

**Conditions if you distribute it.** If you give Pyvot or a modified version of it to others (including publishing it online, selling it, or giving it outside your organization):
- The version you distribute must be licensed under the **same license** (GPL-3.0-or-later). You may not make it closed-source or add terms that restrict the recipients' rights.
- You must provide the **source code** along with the program, or clearly state how to obtain it.
- You must keep the copyright and license notices, and state that you modified the program and when.
- These conditions apply only to **distribution**. If you use Pyvot yourself or inside your organization, even modified, you have no obligations as long as you do not give it to others.

**No warranty.** Pyvot is provided **"AS IS"**. To the extent permitted by applicable law, **there is no warranty** of any kind, express or implied, including fitness for a particular purpose, error-free operation or reliability. The entire risk of using the program is with you, and the authors **shall not be liable** for any damages, including data loss (sections 15 and 16 of the license). Back up important projects regularly and use version control (Git).

**Mandatory law is not affected.** This disclaimer of warranty and liability applies only to the extent permitted by applicable law. It does not restrict rights you have under mandatory rules that cannot be waived by contract or license, such as consumer protection laws (in Turkey, Law No. 6502 on Consumer Protection) or liability for intent or gross negligence.

**The projects you create are yours.** Pyvot's license covers Pyvot itself; it does not cover the code you write or the projects you create with it. In addition, as an **additional permission** under section 7 of the license: the files that the new-project wizard generates from its templates (for example `main.py`, `README.md`, the `.vscode` settings) may be used, modified and distributed under any license you choose, or none, without the conditions of the GPL (see [licenses/template-exception.txt](licenses/template-exception.txt)).

**Third-party components.** Pyvot includes the open-source components listed in the table above; each is copyrighted by its owners and distributed under its own license. The Qt libraries are under the LGPL-3.0 and are installed as separate files under `_internal\PySide6`: you have the right to replace them with compatible Qt files that you modified or built yourself. Qt's source code is available at https://download.qt.io/official_releases/qt/ and PySide6's at https://code.qt.io/cgit/pyside/pyside-setup.git/.

**Packages installed by templates.** The packages that project templates install (pandas, matplotlib, Flask, FastAPI, PySide6, pygame-ce…) are not distributed with Pyvot; they are downloaded from PyPI to your computer when you create a project and come with their own licenses. When you distribute projects that use them, complying with those licenses is up to you.

</details>

<details>
<summary><b>🇫🇷 Français</b></summary>

**Licence.** Pyvot est un logiciel libre et open source, distribué sous la licence publique générale GNU (GNU General Public License), **version 3 ou (à votre choix) toute version ultérieure**. Le texte intégral se trouve dans le fichier [LICENSE](LICENSE). Cette section n'est qu'un résumé : seul le texte officiel anglais de la licence fait foi. Ce résumé ne constitue pas un conseil juridique.

**Ce que vous pouvez faire**
- Utiliser Pyvot gratuitement, **pour tout usage**, personnel ou commercial.
- Étudier le code source, le **modifier** et l'adapter à vos besoins.
- **Partager** des copies de Pyvot et de vos versions modifiées, y compris contre rémunération.

**Conditions en cas de distribution.** Si vous transmettez Pyvot ou une version modifiée à d'autres personnes (publication en ligne, vente ou transmission hors de votre organisation comprises) :
- La version distribuée doit être placée sous la **même licence** (GPL-3.0-or-later). Vous ne pouvez pas la rendre propriétaire ni ajouter des conditions qui restreignent les droits des destinataires.
- Vous devez fournir le **code source** avec le programme, ou indiquer clairement comment l'obtenir.
- Vous devez conserver les mentions de droit d'auteur et de licence, et indiquer que vous avez modifié le programme, ainsi que la date.
- Ces conditions ne s'appliquent qu'à la **distribution**. Si vous utilisez Pyvot vous-même ou au sein de votre organisation, même modifié, vous n'avez aucune obligation tant que vous ne le transmettez pas à d'autres.

**Aucune garantie.** Pyvot est fourni **« EN L'ÉTAT » (AS IS)**. Dans les limites permises par la loi applicable, **aucune garantie** n'est donnée, expresse ou implicite, notamment d'adéquation à un usage particulier, de fonctionnement sans erreur ou de fiabilité. Vous assumez l'intégralité des risques liés à l'utilisation du programme et les auteurs **ne pourront être tenus responsables** d'aucun dommage, y compris la perte de données (articles 15 et 16 de la licence). Sauvegardez régulièrement vos projets importants et utilisez un gestionnaire de versions (Git).

**Les dispositions impératives restent applicables.** Cette exclusion de garantie et de responsabilité ne s'applique que dans la mesure permise par la loi applicable. Elle ne limite pas les droits que vous tirez de règles impératives auxquelles un contrat ou une licence ne peut déroger, comme le droit de la consommation (en Turquie, la loi n° 6502 sur la protection des consommateurs) ou la responsabilité pour faute intentionnelle ou lourde.

**Les projets que vous créez vous appartiennent.** La licence de Pyvot couvre Pyvot lui-même ; elle ne couvre ni le code que vous écrivez ni les projets que vous créez avec lui. De plus, à titre d'**autorisation supplémentaire** au sens de l'article 7 de la licence : les fichiers que l'assistant de nouveau projet génère à partir de ses modèles (par exemple `main.py`, `README.md`, les réglages `.vscode`) peuvent être utilisés, modifiés et distribués sous la licence de votre choix, ou sans licence, sans être soumis aux conditions de la GPL (voir [licenses/template-exception.txt](licenses/template-exception.txt)).

**Composants tiers.** Pyvot inclut les composants open source listés dans le tableau ci-dessus ; chacun appartient à ses auteurs et est distribué sous sa propre licence. Les bibliothèques Qt sont sous LGPL-3.0 et installées sous forme de fichiers séparés dans `_internal\PySide6` : vous avez le droit de les remplacer par des fichiers Qt compatibles que vous avez modifiés ou compilés vous-même. Le code source de Qt est disponible sur https://download.qt.io/official_releases/qt/ et celui de PySide6 sur https://code.qt.io/cgit/pyside/pyside-setup.git/.

**Paquets installés par les modèles.** Les paquets installés par les modèles de projet (pandas, matplotlib, Flask, FastAPI, PySide6, pygame-ce…) ne sont pas distribués avec Pyvot ; ils sont téléchargés depuis PyPI sur votre ordinateur lors de la création d'un projet et sont soumis à leurs propres licences. Si vous distribuez des projets qui les utilisent, il vous appartient de respecter ces licences.

</details>

<details>
<summary><b>🇪🇸 Español</b></summary>

**Licencia.** Pyvot es software libre y de código abierto, distribuido bajo la Licencia Pública General de GNU (GNU General Public License), **versión 3 o (a su elección) cualquier versión posterior**. El texto completo está en el archivo [LICENSE](LICENSE). Esta sección es solo un resumen: lo que tiene validez legal es el texto oficial en inglés de la licencia. Este resumen no constituye asesoramiento legal.

**Lo que puede hacer**
- Usar Pyvot gratuitamente para **cualquier fin**, personal o comercial.
- Estudiar el código fuente, **modificarlo** y adaptarlo a sus necesidades.
- **Compartir** copias de Pyvot y de sus versiones modificadas, incluso cobrando por ello.

**Condiciones si lo distribuye.** Si entrega Pyvot o una versión modificada a otras personas (incluido publicarlo en internet, venderlo o entregarlo fuera de su organización):
- La versión que distribuya debe tener la **misma licencia** (GPL-3.0-or-later). No puede convertirla en software cerrado ni añadir condiciones que restrinjan los derechos de quienes la reciben.
- Debe proporcionar el **código fuente** junto con el programa, o indicar claramente cómo obtenerlo.
- Debe conservar los avisos de derechos de autor y de licencia, e indicar que modificó el programa y cuándo.
- Estas condiciones solo se aplican a la **distribución**. Si usa Pyvot usted mismo o dentro de su organización, aunque lo haya modificado, no tiene ninguna obligación mientras no lo entregue a otros.

**Sin garantía.** Pyvot se ofrece **"TAL CUAL" (AS IS)**. En la medida en que lo permita la ley aplicable, **no se otorga ninguna garantía**, expresa o implícita, incluida la idoneidad para un fin determinado, el funcionamiento sin errores o la fiabilidad. Usted asume todo el riesgo derivado del uso del programa y los autores **no serán responsables** de ningún daño, incluida la pérdida de datos (secciones 15 y 16 de la licencia). Haga copias de seguridad de sus proyectos importantes con regularidad y use control de versiones (Git).

**Las normas imperativas no se ven afectadas.** Esta exclusión de garantía y de responsabilidad solo se aplica en la medida en que lo permita la ley aplicable. No limita los derechos que le otorgan normas imperativas que no pueden excluirse por contrato o licencia, como la legislación de protección del consumidor (en Turquía, la Ley n.º 6502 de Protección del Consumidor) o la responsabilidad por dolo o culpa grave.

**Los proyectos que crea son suyos.** La licencia de Pyvot cubre a Pyvot en sí; no cubre el código que usted escribe ni los proyectos que crea con él. Además, como **permiso adicional** según la sección 7 de la licencia: los archivos que el asistente de nuevo proyecto genera a partir de sus plantillas (por ejemplo `main.py`, `README.md`, la configuración de `.vscode`) pueden usarse, modificarse y distribuirse bajo la licencia que usted elija, o sin licencia, sin las condiciones de la GPL (consulte [licenses/template-exception.txt](licenses/template-exception.txt)).

**Componentes de terceros.** Pyvot incluye los componentes de código abierto enumerados en la tabla anterior; cada uno pertenece a sus autores y se distribuye bajo su propia licencia. Las bibliotecas de Qt están bajo la LGPL-3.0 y se instalan como archivos separados en `_internal\PySide6`: tiene derecho a sustituirlas por archivos de Qt compatibles que usted haya modificado o compilado. El código fuente de Qt está en https://download.qt.io/official_releases/qt/ y el de PySide6 en https://code.qt.io/cgit/pyside/pyside-setup.git/.

**Paquetes instalados por las plantillas.** Los paquetes que instalan las plantillas de proyecto (pandas, matplotlib, Flask, FastAPI, PySide6, pygame-ce…) no se distribuyen con Pyvot; se descargan de PyPI a su ordenador al crear un proyecto y tienen sus propias licencias. Si distribuye proyectos que los usan, le corresponde a usted cumplir esas licencias.

</details>

<details>
<summary><b>🇧🇷 Português</b></summary>

**Licença.** O Pyvot é software livre e de código aberto, distribuído sob a Licença Pública Geral GNU (GNU General Public License), **versão 3 ou (a seu critério) qualquer versão posterior**. O texto completo está no arquivo [LICENSE](LICENSE). Esta seção é apenas um resumo: o que tem validade jurídica é o texto oficial em inglês da licença. Este resumo não constitui aconselhamento jurídico.

**O que você pode fazer**
- Usar o Pyvot gratuitamente para **qualquer finalidade**, pessoal ou comercial.
- Estudar o código-fonte, **modificá-lo** e adaptá-lo às suas necessidades.
- **Compartilhar** cópias do Pyvot e das suas versões modificadas, inclusive mediante pagamento.

**Condições se você o distribuir.** Se você entregar o Pyvot ou uma versão modificada a outras pessoas (incluindo publicá-lo na internet, vendê-lo ou entregá-lo fora da sua organização):
- A versão distribuída deve usar a **mesma licença** (GPL-3.0-or-later). Você não pode torná-la de código fechado nem acrescentar condições que restrinjam os direitos de quem a recebe.
- Você deve fornecer o **código-fonte** junto com o programa, ou indicar claramente como obtê-lo.
- Você deve manter os avisos de direitos autorais e de licença, e informar que modificou o programa e quando.
- Essas condições só se aplicam à **distribuição**. Se você usar o Pyvot sozinho ou dentro da sua organização, mesmo modificado, não tem nenhuma obrigação enquanto não o entregar a outras pessoas.

**Sem garantia.** O Pyvot é fornecido **"NO ESTADO EM QUE SE ENCONTRA" (AS IS)**. Na medida permitida pela lei aplicável, **não há nenhuma garantia**, expressa ou implícita, incluindo adequação a uma finalidade específica, funcionamento sem erros ou confiabilidade. Todo o risco do uso do programa é seu, e os autores **não serão responsáveis** por nenhum dano, incluindo perda de dados (seções 15 e 16 da licença). Faça backup dos seus projetos importantes regularmente e use controle de versão (Git).

**As normas imperativas não são afetadas.** Esta exclusão de garantia e de responsabilidade só se aplica na medida permitida pela lei aplicável. Ela não limita os direitos que você tem por normas imperativas que não podem ser afastadas por contrato ou licença, como as leis de defesa do consumidor (na Turquia, a Lei n.º 6502 de Proteção do Consumidor) ou a responsabilidade por dolo ou culpa grave.

**Os projetos que você cria são seus.** A licença do Pyvot cobre o próprio Pyvot; ela não cobre o código que você escreve nem os projetos que você cria com ele. Além disso, como **permissão adicional** nos termos da seção 7 da licença: os arquivos que o assistente de novo projeto gera a partir dos seus modelos (por exemplo `main.py`, `README.md`, as configurações de `.vscode`) podem ser usados, modificados e distribuídos sob a licença que você escolher, ou sem licença, sem as condições da GPL (veja [licenses/template-exception.txt](licenses/template-exception.txt)).

**Componentes de terceiros.** O Pyvot inclui os componentes de código aberto listados na tabela acima; cada um pertence aos seus autores e é distribuído sob sua própria licença. As bibliotecas do Qt estão sob a LGPL-3.0 e são instaladas como arquivos separados em `_internal\PySide6`: você tem o direito de substituí-las por arquivos do Qt compatíveis que você mesmo modificou ou compilou. O código-fonte do Qt está em https://download.qt.io/official_releases/qt/ e o do PySide6 em https://code.qt.io/cgit/pyside/pyside-setup.git/.

**Pacotes instalados pelos modelos.** Os pacotes que os modelos de projeto instalam (pandas, matplotlib, Flask, FastAPI, PySide6, pygame-ce…) não são distribuídos com o Pyvot; eles são baixados do PyPI para o seu computador quando você cria um projeto e têm suas próprias licenças. Ao distribuir projetos que os usam, cabe a você cumprir essas licenças.

</details>
