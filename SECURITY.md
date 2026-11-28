# Güvenlik politikası / Security policy

<details open>
<summary><b>🇹🇷 Türkçe</b></summary>

## Desteklenen sürümler

Pyvot gönüllü olarak geliştirilen, erken aşamadaki bir projedir. Güvenlik düzeltmeleri yalnızca **en son sürüme** (nightly) yapılır. Lütfen bir sorun bildirmeden önce en son sürümü deneyin.

## Güvenlik açığı nasıl bildirilir?

**Güvenlik açıklarını herkese açık bir "issue" olarak bildirmeyin.** Bunun yerine GitHub'ın özel bildirim özelliğini kullanın:

👉 https://github.com/yunusemrecan/ahmetproje/security/advisories/new

(Deponun **Security** sekmesi › **Report a vulnerability**.) Bu bildirimi yalnızca proje yöneticileri görür.

Bildiriminizde mümkünse şunlar olsun:
- Etkilenen Pyvot sürümü ve Windows sürümü
- Açığın ne olduğu ve neye yol açabileceği
- Adım adım yeniden üretme yolu (örnek dosya, proje ya da ekran görüntüsü)
- Biliyorsanız önerdiğiniz düzeltme

## Sonrasında ne olur?

- Bildiriminizi aldığımızı olabildiğince kısa sürede yanıtlamaya çalışırız. Proje gönüllüler tarafından yürütüldüğü için kesin bir süre taahhüt edemiyoruz.
- Açığı doğrularsak bir düzeltme hazırlar, yeni sürümü yayımlar ve isterseniz sizi bildirim sahibi olarak anarız.
- Düzeltme yayımlanana kadar açığı herkese duyurmamanızı rica ederiz.

## Kapsam

Kapsamda olanlar:
- Pyvot'un kendi kodu ve kurulum dosyası
- Pyvot'un sizin izniniz olmadan bir şey çalıştırması, indirmesi ya da dosyalarınızı değiştirmesi
- Ayarlar ve proje listesi gibi dosyaların kötüye kullanılabilmesi

Kapsam dışı olanlar:
- Pyvot'un tasarım gereği yaptıkları: sizin açtığınız projenin kodunu çalıştırmak, sizin seçtiğiniz paketleri PyPI'den kurmak. Güvenmediğiniz kodu ya da paketleri çalıştırmayın.
- Üçüncü taraf bileşenlerdeki açıklar: Python, Qt, Chromium, Monaco, uv, Ruff. Bunları ilgili projeye bildirin. Pyvot'un eski ve açığı olan bir sürümünü dağıttığını fark ederseniz bunu bize bildirebilirsiniz.

</details>

<details>
<summary><b>🇬🇧 English</b></summary>

## Supported versions

Pyvot is an early-stage project developed by volunteers. Security fixes are made only to the **latest release** (nightly). Please try the latest release before reporting a problem.

## How to report a vulnerability

**Do not report security vulnerabilities as public issues.** Use GitHub's private reporting instead:

👉 https://github.com/yunusemrecan/ahmetproje/security/advisories/new

(The repository's **Security** tab › **Report a vulnerability**.) Only the project maintainers can see these reports.

If possible, please include:
- The affected Pyvot version and Windows version
- What the vulnerability is and what it could lead to
- Step-by-step instructions to reproduce it (a sample file, project or screenshot)
- A suggested fix, if you have one

## What happens next

- We will try to acknowledge your report as soon as possible. As the project is run by volunteers, we cannot commit to a fixed timeline.
- If we confirm the issue, we will prepare a fix, publish a new release and, if you wish, credit you.
- Please do not disclose the vulnerability publicly until a fix is released.

## Scope

In scope:
- Pyvot's own code and installer
- Pyvot running, downloading or changing anything without your consent
- Abuse of files such as the settings or the project list

Out of scope:
- What Pyvot does by design: running the code of a project you open, installing packages you choose from PyPI. Do not run code or packages you do not trust.
- Vulnerabilities in third-party components: Python, Qt, Chromium, Monaco, uv, Ruff. Report those to the respective project. If you notice that Pyvot ships an outdated, vulnerable version of one, you can report that to us.

</details>
