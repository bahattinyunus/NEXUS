

# 🌌 NEXUS: Cognitive Knowledge Fabric (Living Prototype)

[![License: MIT](https://img.shields.io/badge/License-MIT-black.svg)](LICENSE)
[![Stack](https://img.shields.io/badge/stack-FastAPI%20%E2%80%A2%20Python%203.11-blue)](#)
[![Status](https://img.shields.io/badge/status-genesis--node-9b59b6)](#)

**NEXUS**, fiziksel ve dijital kütüphaneler, kurum arşivleri, sensör akışları ve kolektif hafızayı tek bir sinir dokusunda birleştiren yeni nesil bir **Knowledge OS** vizyonudur. Bu depo konseptten öteye geçip gerçek bir düğüm (node) inşa etmeye başlamak için açılmıştır.

> *“Geleceğin arşivleri sessiz raflar değil, düşünce hızında tepki veren canlı organizmalardır.”*

---

## 🧬 Manifesto 2.0

- **Bilgi akışkandır.** Arşivlenmez, sürekli dolaşıma sokulur.
- **Nodes are sovereign.** Her NEXUS düğümü otonomdur ama ortak protokole sadıktır.
- **Experience must feel telepathic.** Kullanıcı niyeti, anahtar kelimelerden önce anlaşılır.
- **Trust is programmable.** Kimlik, izinsiz veri manipülasyonunu kriptografik olarak reddeder.

---

## 🧱 Monorepo Yapısı

```
.
├── backend/             # FastAPI tabanlı kontrol katmanı
│   ├── app/main.py
│   └── requirements.txt
├── ai_core/             # Vektör, embedding ve arama orkestrasyonu
│   ├── embeddings.py
│   ├── pipeline.py
│   └── vector_store.py
├── .gitignore
└── README.md
```

Yakında şunlar eklenecek:

- `interface/` → Liquid UI deneyimi (React + spatial bileşenler)  
- `infra/` → Helm chart’lar, Terraform modülleri, self-healing operatörler  
- `knowledge-lake/` → Polyglot veri katmanı (Cassandra, Redis, S3, IPFS)

---

## 🧠 Canlı Özellikler (Şu An)

| Özellik | Durum | Açıklama |
| --- | --- | --- |
| Health endpoint | ✅ | `/health` ile node atmosferini ölç |
| Bilgi ingest | ✅ | `/ingest/item` ile bilgi atomu yükle, embedding pipeline’a düşsün |
| Semantik arama | ✅ | `/search/semantic` query → vektör → dummy vector store |
| Manifest ping | ✅ | `/vision` node’un felsefesini döner |

> Bu aşama “Genesis Node”. Vector store hâlen in-memory; amaç mimariyi uçtan uca görmek.

---

## ⚡ Hızlı Başlangıç

### 1. Ortamı hazırla

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r backend/requirements.txt
```

### 2. Düğümü çalıştır

```bash
uvicorn backend.app.main:app --reload --port 8080
```

Alternatif: Docker + Compose ile:

```bash
docker compose up --build
```

### 3. API’yi keşfet

- Health: `GET http://localhost:8080/health`
- Bilgi ingest:

```bash
curl -X POST http://localhost:8080/ingest/item \
  -H "Content-Type: application/json" \
  -d '{
    "id": "book-neo-1",
    "title": "Distopik ama umutlu",
    "description": "AR/VR destekli umut vuruşu",
    "source": "physical://ankara.archive",
    "tags": ["distopia", "umut"]
  }'
```

- Semantik arama: `POST http://localhost:8080/search/semantic` body `{ "query": "umutlu distopya", "top_k": 3 }`
- Swagger UI: `http://localhost:8080/docs`

---

## 🔮 Yol Haritası

1. **Awakening** – Gerçek embedding sağlayıcıları (OpenAI, Cohere, lokal LLM) + Milvus/Weaviate entegrasyonu  
2. **Immersion** – Liquid UI + spatial computing layer (AR başlıkları, Hololens, Apple Vision)  
3. **Sentient Ops** – Node’lar kendi veri sağlıklarını ölçüp federasyon ağı kurar  
4. **Hive Mind** – Farklı kütüphaneler arası bilgi takası, zero-knowledge kanıtlarla güvenli sinyal paylaşımı

---

## 🤝 Katkı Protokolü

1. **Fork the Matrix** – Depoyu kendi alanına al  
2. **Mutate the Genome** – Yeni bir özellik, ops modülü veya model entegrasyonu ekle  
3. **Open a Portal** – PR aç, otomasyon testleri geçsin, node’un evrim puanı artsın  

Rehber: Kod içinde kısa yorumlarla roadmap ipuçları bulacaksın. Her PR, NEXUS sinir dokusuna yeni bir sinaps eklemek demek.

---

## 📜 Lisans

MIT – Bilginin evrenselliğine inanıyoruz; protokol herkese açık kalacak.

---ਊ瀼愠楬湧∽散瑮牥㸢 㰠畳㹢敄楳湧戠⁹猼牴湯㹧牁瑡䐠湹浡捩㱳猯牴湯㹧⼼畳㹢㰊瀯ਾ

---

<!-- ARAT-DYNAMICS-BRAND -->
<div align="center">

<h3>🌌 NEXUS: Cognitive Knowledge Fabric (Living Prototype) — SİSTEM TASARIMI</h3>

<p>
  <i>Disiplinler arası sistem düşüncesi ve ileri teknoloji odağında geliştirilen proje.</i>
</p>

<p>
  <a href="https://github.com/ARAT-DYNAMICS">
    <img src="https://img.shields.io/badge/ARAT_DYNAMICS-ENGINEERING-0B1F3A?style=for-the-badge" alt="Arat Dynamics Engineering" />
  </a>
  <a href="https://github.com/bahattinyunus/NEXUS#readme">
    <img src="https://img.shields.io/badge/PROJECT%20FOCUS-S%C4%B0STEM%20TASARIMI-C8102E?style=for-the-badge" alt="PROJECT FOCUS: SİSTEM TASARIMI" />
  </a>
  <a href="LICENSE">
    <img src="https://img.shields.io/badge/OPEN_SOURCE-ARAT_DYNAMICS-1E293B?style=for-the-badge" alt="Open source by Arat Dynamics" />
  </a>
</p>

<p>
  <strong>Building What Comes Next</strong><br/>
  <sub>Tasarım &amp; Mühendislik: <a href="https://github.com/ARAT-DYNAMICS"><strong>Arat Dynamics</strong></a> &nbsp;·&nbsp; <a href="https://github.com/bahattinyunus"><strong>Bahattin Yunus ÇETİN</strong></a></sub>
</p>

<p>
  <sub><a href="https://github.com/bahattinyunus/NEXUS#readme">↑ Başa Dön</a></sub>
</p>

</div>
<!-- /ARAT-DYNAMICS-BRAND -->
