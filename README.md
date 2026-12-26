<picture>
    <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="art/hero-mobile-dark.svg">
    <source media="(max-width: 600px)" srcset="art/hero-mobile-light.svg">
    <source media="(prefers-color-scheme: dark)" srcset="art/hero-dark.svg">
    <img src="art/hero-light.svg" width="860" alt="SherlockAI. 1900&#x27;lerin başındaki İstanbul&#x27;da geçen, yapay zekâ destekli bir dedektif oyunu. Büyüteciyle bakan şapkalı bir dedektif.">
</picture>

# SherlockAI

Tarayıcıda oynanan Türkçe bir dedektif oyunu. Odaları ararsın, dört şüpheliyi kendi sorularınla sorgularsın ve tek bir suçlama hakkın olur. Vakaları ve cevapları yapay zekâ yazar. Model kurulu değilse oyun, içindeki hazır vakayla yine oynanır.

<img src="art/shots/acilis.jpg" width="860" alt="Oyunun açılış ekranı: yağmurlu gecede bir köşk ve Her yalan bir iz bırakır yazısı">

## Nasıl oynanır?

<img src="art/shots/mekanlar.jpg" width="424" alt="Olay yerleri ekranı: Kilitli Çalışma Odası ve Kış Bahçesi"> <img src="art/shots/supheliler.jpg" width="424" alt="Şüpheliler ekranı: Leyla Hanım, Cemil Bey, Rauf Efendi ve Sabiha Hanım">
<img src="art/shots/sorgu.jpg" width="424" alt="Sorgu odası: oyuncu Cemil Bey&#x27;e cinayet saatinde nerede olduğunu soruyor"> <img src="art/shots/zihin.jpg" width="424" alt="Zihin Odası: yapay zekâ yardımcıya kanıtlar arasındaki çelişki soruluyor">

Hazır olduğunda son suçlamayı yaparsın. Doğru da olsa yanlış da olsa dosya kapanır.

| Ne yaptın? | Puan |
|---|--:|
| Bulduğun her kanıt | 80 |
| Sorguladığın her şüpheli | 45 |
| Kalan her 6 saniye | 1 |
| Doğru suçlama | 750 |

Yeni vaka açarken temayı, zorluğu (çırak, müfettiş, üstat) ve süreyi (10 ile 90 dakika) sen seçersin.

## Çalıştır

Hesap, anahtar ya da model olmadan başlar. İki yoldan birini seç.

**Docker ile, tek komut:**

```bash
docker run --rm --platform linux/amd64 -p 127.0.0.1:8000:8000 ghcr.io/cigdem-gokdas/sherlockai
```

Bu paket bilgisayarındaki Ollama'yı kendiliğinden görmez. Yapay zekâ için Python yolunu kullan ya da komuta `-e GEMINI_API_KEY=...` ekle.

**Python 3.10 veya üstü ile:**

```bash
git clone https://github.com/cigdem-gokdas/SherlockAi.git
cd SherlockAi
python3 -m venv .venv
source .venv/bin/activate
python -m pip install .
python -m sherlock_ai
```

Sonra iki yolda da tarayıcıda <http://127.0.0.1:8000> adresini aç. Windows'ta `source` satırı yerine `.venv\Scripts\activate` yaz. macOS'ta bütün bu adımları tek komut da yapar: `./scripts/run_macos.command`

## Yapay zekâyı aç

`AI_PROVIDER=auto` iken oyun önce Ollama'yı, sonra Gemini'yi dener. İkisi de yoksa "çevrimdışı güvenli kip" yazar: tek hazır vaka ve hazır cevaplarla oynarsın.

| | Ollama | Gemini | Çevrimdışı |
|---|---|---|---|
| Gereken | Ollama ve bir model | [API anahtarı](https://aistudio.google.com/app/apikey) | hiçbir şey |
| Yeni vaka | var | var | yok |
| Veri nereye gider? | bilgisayarında kalır | Google'a gider | bilgisayarında kalır |

**Ollama ile:** 8 GB bellekli bir Mac için `qwen3:1.7b` iyi bir başlangıç.

```bash
ollama pull qwen3:1.7b
```

**Gemini ile:** `.env.example` dosyasını `.env` adıyla kopyala, anahtarını içine yaz. `.env` Git'e eklenmez.

<details>
<summary><b>Diğer modeller ve bütün ayarlar</b></summary>

| Model | Yaklaşık indirme | Ne zaman? |
|---|--:|---|
| `gemma3:1b` | 815 MB | en hafif seçenek |
| `qwen3:1.7b` | 1,4 GB | varsayılan |
| `qwen3:4b` | 2,5 GB | daha iyi kurgu, daha yavaş |
| `gemma3:4b` | 3,3 GB | daha ağır |

| `.env` ayarı | Ne yapar? | Varsayılan |
|---|---|---|
| `AI_PROVIDER` | `auto`, `ollama`, `gemini` veya `offline` | `auto` |
| `SHERLOCK_MODEL` | Ollama'da kullanılacak model | `qwen3:1.7b` |
| `OLLAMA_HOST` | Ollama'nın adresi | `http://127.0.0.1:11434` |
| `OLLAMA_TIMEOUT` | vaka üretimi için en uzun bekleme, saniye | `180` |
| `GEMINI_API_KEY` | Gemini anahtarı | boş |
| `GEMINI_MODEL` | Gemini modeli | `gemini-3.7-flash` |

</details>

## Nasıl çalışır?

<picture>
    <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="art/akis-mobile-dark.svg">
    <source media="(max-width: 600px)" srcset="art/akis-mobile-light.svg">
    <source media="(prefers-color-scheme: dark)" srcset="art/akis-dark.svg">
    <img src="art/akis-light.svg" width="860" alt="Akış: tarayıcı, API ve oyun kurallarından geçen istek yapay zekâ katmanına gelir. Katman bilgi tabanından kısa metinler alır, önce Ollama&#x27;yı, sonra Gemini&#x27;yi dener, ikisi de yoksa hazır vakayı kullanır.">
</picture>

- **Katil sunucuda saklı kalır.** Çözüm, son suçlamadan önce tarayıcıya gönderilmez.
- **Modelin yazdığı vaka denetlenir.** Dört şüpheli, tek katil, dört mekân ve 6 ile 10 arası kanıt yoksa model bir kez düzeltmeye çalışır. Yine olmazsa hazır vaka açılır.
- **Bilgi tabanı yereldir.** `data/` içindeki metinler 185 parçaya bölünür, soruya en yakın dördü modele verilir. Yeni bir `.txt` eklemek için dosyayı oraya koyup oyunu yeniden başlat.

## Teknolojiler

| Bölüm | Teknoloji | Burada ne yapıyor? |
|---|---|---|
| Sunucu | Python, FastAPI, Uvicorn | oyun oturumları, kurallar ve API |
| Veri denetimi | Pydantic | modelin yazdığı vakayı şemaya göre doğrular |
| Yapay zekâ | Ollama, Gemini API, HTTPX | vaka, şüpheli cevapları ve Zihin Odası |
| Arama | kendi BM25 benzeri aramamız | Türkçe ekleri sadeleştirip ilgili metni bulur |
| Arayüz | HTML, CSS, JavaScript | çerçevesiz, derleme adımı yok |
| Kalite | unittest, Ruff, GitHub Actions | her push'ta test ve kod denetimi |
| Paket | Docker, GitHub Container Registry | oyunu tek komutla açılan bir pakete koyar |

| Klasör | İçinde ne var? |
|---|---|
| `src/sherlock_ai/` | sunucu, oyun kuralları, yapay zekâ ve arama |
| `web/` | arayüz ve görseller |
| `data/` | bilgi tabanının metinleri |
| `tests/` | uçtan uca ve sağlayıcı testleri |
| `archive/v1-cli/` | oyunun ilk komut satırı sürümü |

## Geliştir

```bash
python -m pip install ".[dev]"
python -m ruff check src tests scripts
python -m unittest discover -s tests
python scripts/check_rag.py
```

Beş test birkaç saniyede biter. Sunucu açıkken API belgesi <http://127.0.0.1:8000/gelistirici> adresinde. 8000 doluysa: `uvicorn sherlock_ai.api:app --port 8010`

## Sınırlar

- Oyunlar bellekte tutulur. Sunucu kapanınca açık dosyalar kaybolur.
- Çevrimdışı kipte tek vaka vardır ve şüpheliler hazır cevaplar verir.
- Vakanın kalitesi seçtiğin modele bağlıdır.

## Lisans

[Apache 2.0](LICENSE). Kodu kullanabilir, değiştirebilir ve paylaşabilirsin.

`data/sherlock_metinleri.txt` bu lisansın dışındadır: Conan Doyle'dan çeviriler içeriyor ve çevirinin kaynağı belgeli değil. Projeyi yeniden yayımlayacaksan onun yerine kendi metinlerini koy. Ayrıntı: [NOTICE](NOTICE).
