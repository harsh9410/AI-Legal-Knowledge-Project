# ⚖️ Mini LegalX AI Knowledge Centre

> **LegalX AI/ML Internship — Round 2 Assessment Project**  
> An automated AI-powered system that processes raw legal content and converts it into structured, beginner-friendly legal knowledge — with a context-aware legal assistant.

---

## 📌 Project Overview

**Mini LegalX AI Knowledge Centre** is a full-stack AI application built to solve a real product problem:

> *Ordinary citizens cannot easily understand complex Indian laws.*

Instead of manually writing summaries or hardcoding legal content, this system **automatically**:

1. Accepts raw legal text (Acts, provisions, rules)
2. Uses **Groq LLM (Llama 3.3 70B)** to generate structured legal knowledge
3. Stores and displays it as legal cards, summaries, and key information
4. Powers a **context-grounded AI Legal Assistant** that answers user questions only from the selected topic
5. Lets users **listen to legal summaries and AI answers** via built-in Text-to-Speech (English & Hindi)

This project demonstrates **automation, product thinking, AI engineering, and scalable architecture** — not a simple API wrapper.

---

## 🎯 Problem Statement

Indian legal content is often written in complex language. Non-lawyers struggle to understand:

- What a law is about
- What rights they have
- What penalties exist
- Who can benefit from the law

**Solution:** Paste any legal text → AI automatically generates a complete legal knowledge package → Users can browse and ask questions in simple language.

---

## ✨ Key Features

| Feature | Description |
|---------|-------------|
| **Legal Cards** | Auto-generated topic name, one-line description, and Read More text |
| **Legal Summary** | Max 250 words, plain language, explains purpose and importance |
| **Key Information Extraction** | Structured output: Key Rights, Important Provisions, Important Penalties, Who Can Benefit |
| **AI Legal Assistant** | Context-aware Q&A — answers only from selected topic, avoids hallucination |
| **Process Any Legal Topic** | POCSO, RTI, Consumer Protection, GST, Cyber Crime — any pasted content |
| **Persistent Storage** | Processed topics saved to JSON for reuse across sessions |
| **Pre-loaded Sample Topics** | POCSO Act, RTI Act, Consumer Protection Act included for demo |
| **Text-to-Speech (Listen)** | Legal summaries and AI answers can be played as audio in English or Hindi |

---

## 🤖 How Automation Works (Not Manual)

```
Raw Legal Text
      │
      ▼
┌─────────────────────────────────────┐
│   Groq LLM (Llama 3.3 70B)          │
│   + Structured JSON Prompt          │
│   + response_format: json_object     │
└─────────────────────────────────────┘
      │
      ▼
Structured Legal Knowledge
  ├── Legal Card (name, description, read more)
  ├── Summary (≤250 words)
  ├── Key Rights
  ├── Important Provisions
  ├── Important Penalties
  └── Who Can Benefit
      │
      ▼
Saved to topics.json → Browse UI + AI Assistant Context
      │
      ▼
Optional: gTTS converts summary / answers → MP3 audio (Listen button)
```

**For Q&A**, the assistant receives the full structured context (summary + rights + provisions + penalties + source text) and is instructed to:

- Answer only from provided context
- Reply with *"I could not find this information in the selected legal topic."* if answer is not in context
- Keep language simple for non-legal users

---

## 🏗️ System Architecture

```mermaid
flowchart TB
    subgraph UI["Streamlit Frontend"]
        A[Browse Topics Tab]
        B[Process Content Tab]
        C[AI Assistant Tab]
    end

    subgraph Core["Application Layer"]
        D[app.py]
        E[topics.py]
        F[prompts.py]
        G[llm.py]
        L[tts.py]
    end

    subgraph AI["AI Layer"]
        H[Groq API]
        I[Llama 3.3 70B Versatile]
        M[gTTS - Google Text-to-Speech]
    end

    subgraph Storage["Data Layer"]
        J[(data/topics.json)]
        K[(data/sample_topics.json)]
    end

    A --> D
    B --> D
    C --> D
    D --> E
    D --> G
    D --> L
    G --> F
    G --> H
    H --> I
    L --> M
    E --> J
    E --> K
    B -->|Auto-generate| G
    C -->|Context Q&A| G
    A -->|Listen summary| L
    C -->|Listen answer| L
```

---

## 🛠️ Tech Stack

| Layer | Technology | Why Used |
|-------|------------|----------|
| **Frontend / UI** | [Streamlit](https://streamlit.io/) | Fast prototyping, clean tabs, chat UI, ideal for AI demos |
| **LLM Provider** | [Groq API](https://groq.com/) | Ultra-fast inference, free tier, production-ready |
| **Model** | `llama-3.3-70b-versatile` | Strong reasoning for legal text structuring and Q&A |
| **AI SDK** | `groq` Python SDK | Official client with JSON mode support |
| **Prompt Engineering** | Custom prompts in `prompts.py` | Controlled output format, anti-hallucination rules |
| **Config** | `python-dotenv` | Secure API key management via `.env` |
| **Storage** | JSON file (`data/topics.json`) | Lightweight, portable, easy to scale to DB later |
| **Text-to-Speech** | [gTTS](https://pypi.org/project/gTTS/) | Free Google TTS; English + Hindi; no extra API key |
| **Language** | Python 3.11+ | AI/ML ecosystem, rapid development |

---

## 📁 Project Structure

```
legalx-ai-knowledge-centre/
│
├── app.py                  # Streamlit UI — 3 tabs (Browse, Process, Assistant)
├── llm.py                  # Groq API integration (process + Q&A)
├── prompts.py              # System & user prompts for AI pipeline
├── topics.py               # Topic load/save and context builder
├── tts.py                  # Text-to-Speech — gTTS audio generation + Listen UI
│
├── data/
│   ├── sample_topics.json  # Pre-loaded demo topics (POCSO, RTI, Consumer)
│   └── topics.json         # Auto-generated at runtime (gitignored)
│
├── requirements.txt        # Python dependencies
├── .env.example            # Environment variable template
├── .gitignore
├── run.bat                 # One-click run (Windows)
├── run.ps1                 # PowerShell run script
└── README.md
```

---

## 🧠 AI Engineering Details

### 1. Legal Content Processing Pipeline

- **Input:** Raw legal text from user
- **Output:** Strict JSON schema with 8 fields
- **Temperature:** `0.3` (factual, consistent)
- **JSON Mode:** `response_format={"type": "json_object"}` for reliable parsing

### 2. Context-Grounded Q&A (RAG-style without vector DB)

- `build_context()` assembles summary + structured fields + source text
- Assistant prompt enforces **context-only answers**
- Fallback message when information is missing — reduces hallucination

### 3. Prompt Design Principles

| Principle | Implementation |
|-----------|----------------|
| Simple language | "Explain for ordinary people (non-legal users)" |
| No hallucination | "Do not invent information not in source text" |
| Structured output | Fixed JSON schema in processing prompt |
| Safe Q&A | Exact fallback string when answer unavailable |

### 4. Text-to-Speech (Accessibility)

Many users find it easier to **listen** than to read long legal text. The app uses **gTTS** to convert text into MP3 audio on demand.

| Detail | Implementation |
|--------|----------------|
| Library | `gTTS` (Google Text-to-Speech) |
| Languages | English (`en`) and Hindi (`hi`) |
| Where available | Legal Summary (Browse / Process tabs) and AI Assistant answers |
| UI | Language dropdown + **🔊 Listen** button → inline audio player |
| Caching | Generated audio cached in Streamlit session state for replay |
| API key | Not required — uses Google's public TTS endpoint |
| Internet | Required when generating audio |

**Why gTTS?** Free, simple to integrate, and sufficient for demo and internship submissions. For production, this can be upgraded to **Google Cloud Text-to-Speech** (Neural voices) without changing the UI flow.

---

## 🚀 Installation & Setup

### Prerequisites

- Python 3.11 or higher
- Groq API key ([Get free key](https://console.groq.com/))
- Active internet connection (for Groq API and Text-to-Speech)

### Step 1 — Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/legalx-ai-knowledge-centre.git
cd legalx-ai-knowledge-centre
```

### Step 2 — Create virtual environment

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### Step 3 — Configure environment variables

```powershell
copy .env.example .env
```

Edit `.env`:

```env
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=llama-3.3-70b-versatile
```

### Step 4 — Run the application

**Option A — Using run script (recommended on Windows):**

```powershell
.\run.bat
```

**Option B — Manual:**

```powershell
venv\Scripts\activate
streamlit run app.py
```

Open: **http://localhost:8501**

---

## 📖 How to Use

### Tab 1 — Browse Topics

- Select from pre-loaded topics: **POCSO Act**, **RTI Act**, **Consumer Protection Act**
- View legal card, summary, key rights, provisions, penalties, and beneficiaries
- Under **Legal Summary**, choose **English** or **Hindi** and click **🔊 Listen** to hear the summary

### Tab 2 — Process Content

1. Enter optional topic name (e.g. `GST Registration`)
2. Paste raw legal text
3. Click **Generate Legal Knowledge**
4. AI auto-creates full structured output and saves it

**Example legal text to paste:**

```
The Goods and Services Tax (GST) is an indirect tax in India. Businesses whose turnover
crosses the prescribed limit must register under GST. Registration provides a GSTIN
required to collect tax and claim input credit. Non-registration or late filing can lead
to penalties and interest.
```

### Tab 3 — AI Assistant

1. Select a legal topic
2. Ask questions in plain language
3. After each AI reply, use **🔊 Listen** to hear the answer aloud (English or Hindi)

**Sample questions:**

- `What is punishment under POCSO?`
- `How many days does the government have to reply under RTI?`
- `Who can file a consumer complaint?`

---

## ☁️ Deployment (Streamlit Cloud)

1. Push code to GitHub (do **not** commit `.env`)
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your repo
4. Set **Main file path:** `app.py`
5. Add secrets in Streamlit Cloud:

```toml
GROQ_API_KEY = "your_key"
GROQ_MODEL = "llama-3.3-70b-versatile"
```

6. Deploy → share live link in submission

---

## 📦 Submission Checklist (LegalX Round 2)

| Item | Status |
|------|--------|
| GitHub Repository Link | ⬜ Add your repo URL |
| README Documentation | ✅ This file |
| Demo Video | ⬜ Record 3–5 min walkthrough |
| Deployment Link | ⬜ Add Streamlit Cloud URL |
| Architecture Diagram | ✅ Included above (Mermaid) |

---

## 🔮 Future Scalability (Product Thinking)

| Current | Future Enhancement |
|---------|-------------------|
| JSON file storage | PostgreSQL / MongoDB |
| Context-based Q&A | Vector DB (Chroma/Pinecone) + LangChain/LlamaIndex |
| Single user | Multi-user auth + admin panel |
| Text input only | PDF/URL legal document ingestion |
| gTTS (basic voices) | Google Cloud Neural TTS / ElevenLabs for studio-quality audio |
| English + Hindi TTS | Regional languages (Tamil, Marathi, Bengali, etc.) |
| Streamlit UI | React + FastAPI microservices |

---

## 🧪 Sample Output

**Input:** POCSO Act legal text  
**Auto-generated:**

- **Card:** "A law that protects children from sexual abuse and exploitation."
- **Summary:** Plain-language 250-word explanation
- **Key Rights:** Protection, reporting, child-friendly trial, compensation
- **Penalties:** Imprisonment, fines, life imprisonment for severe offences
- **Q&A:** "What is punishment under POCSO?" → Context-grounded answer
- **Listen:** Summary or answer played as audio via **🔊 Listen** button

---

## ⚠️ Disclaimer

This application is built for **educational and internship assessment purposes only**.  
It does **not** constitute legal advice. Always consult a qualified lawyer for legal matters.

---

## 👤 Author

**Your Name**  
LegalX AI/ML Internship — Round 2 Candidate  
GitHub: [@YOUR_USERNAME](https://github.com/YOUR_USERNAME)  
Email: your.email@example.com

---

## 📄 License

This project was created as part of the **LegalX AI/ML Internship Assessment**.

---

<p align="center">
  Built with ❤️ using Streamlit + Groq AI + gTTS for <strong>LegalX</strong>
</p>
