# ⚖️ LegalLens AI

> AI-Powered Contract Intelligence Platform built using **React, FastAPI, Google Gemini AI, and Sentence Transformers**.

LegalLens AI helps users analyze lengthy legal contracts within seconds by generating AI-powered summaries, identifying legal risks, extracting important clauses, performing semantic search, and providing an interactive AI chat assistant for contract-related queries.

---
test live at :https://legal-lens-ai-drab.vercel.app/

# ✨ Features

- 📄 AI-generated Executive Summary
- ⚠️ Contract Risk Analysis
- ❤️ Contract Health Score
- 📑 Automatic Clause Detection
  - Termination Clause
  - Confidentiality Clause
  - Liability Clause
- 🤖 AI Chat with Contract
- 🔍 Semantic Search
- 💡 AI Suggestions & Recommendations
- 📊 CSV Report Generation
- 🎨 Responsive Modern Dashboard

---

# 🛠️ Tech Stack

## Frontend

- React (Vite)
- Axios
- CSS3

## Backend

- FastAPI
- Python 3.11
- Uvicorn

## AI & NLP

- Google Gemini AI
- Sentence Transformers
- HuggingFace Embeddings

## PDF Processing

- pdfplumber
- PyPDF2

---

# 📁 Project Structure

```
LegalLens-AI
│
├── backend
│   ├── services
│   │   ├── contract_analyzer.py
│   │   ├── llm_service.py
│   │   ├── semantic_search.py
│   │   ├── report_generator.py
│   │   └── chat_service.py
│   │
│   ├── utils
│   │   └── preprocess.py
│   │
│   ├── outputs
│   │   ├── reports
│   │   └── json
│   │
│   ├── app.py
│   ├── config.py
│   ├── requirements.txt
│   └── .env
│
├── frontend
│   ├── src
│   │   ├── components
│   │   ├── services
│   │   ├── styles
│   │   └── App.jsx
│   │
│   ├── public
│   ├── package.json
│   └── vite.config.js
│
└── README.md
```

---

# ⚙️ Installation & Setup

## Step 1 : Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/LegalLens-AI.git

cd LegalLens-AI
```

---

# Backend Setup

## Create Virtual Environment

Windows

```bash
python -m venv venv
```

Activate Virtual Environment

```bash
venv\Scripts\activate
```

Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create a `.env` file inside the backend folder.

```
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

---

## Run Backend Server

```bash
uvicorn app:app --reload
```

Backend will start at

```
http://127.0.0.1:8000
```

---

# Frontend Setup

Navigate to frontend directory

```bash
cd frontend
```

Install packages

```bash
npm install
```

Start React application

```bash
npm run dev
```

Frontend runs at

```
http://localhost:5173
```

---

# 🚀 How to Run the Project

### 1. Start Backend

```bash
cd backend

venv\Scripts\activate

uvicorn app:app --reload
```

---

### 2. Start Frontend

```bash
cd frontend

npm install

npm run dev
```

---

### 3. Open Browser

```
http://localhost:5173
```

---

### 4. Upload a Contract

- Upload any legal PDF.
- Wait for AI analysis.
- Explore:
  - Executive Summary
  - Risk Analysis
  - Clause Detection
  - Semantic Search
  - AI Chat
  - CSV Report

---

# 🧠 Solution Approach

LegalLens AI follows a modular AI pipeline to analyze legal contracts.

### Step 1 — Upload Contract

The user uploads a PDF contract using the React frontend.

The PDF is sent to the FastAPI backend.

---

### Step 2 — PDF Processing

The backend extracts text from the uploaded PDF.

Processing includes:

- PDF validation
- Text extraction
- Cleaning
- Formatting

---

### Step 3 — AI Contract Analysis

The extracted contract is analyzed using Google Gemini AI.

The AI generates:

- Executive Summary
- Risk Analysis
- Suggestions
- Contract Insights

---

### Step 4 — Clause Detection

Important legal clauses are identified automatically.

Examples include:

- Termination Clause
- Confidentiality Clause
- Liability Clause

---

### Step 5 — Risk Assessment

The analyzer evaluates:

- Missing clauses
- High-risk language
- Ambiguous terms
- Overall contract quality

The output includes:

- Risk Score
- Contract Health Score

---

### Step 6 — Semantic Search

The contract text is converted into embeddings using Sentence Transformers.

When the user enters a query:

- Query embedding is generated.
- Cosine similarity is calculated.
- Relevant contract sections are returned.

Unlike keyword search, semantic search retrieves contextually similar content.

---

### Step 7 — AI Chat

Users can ask questions about the uploaded contract.

The contract text and user query are sent to Google Gemini AI to generate contextual responses.

---

### Step 8 — Report Generation

The analyzed results are exported into a CSV report for download.

---

# 🏗️ System Architecture

```text
                 React Frontend
                        │
                        │
                 Upload PDF Contract
                        │
                        ▼
                 FastAPI Backend
                        │
                        ▼
               PDF Text Extraction
                        │
                        ▼
              Contract Analyzer Service
                        │
      ┌─────────────────┼─────────────────┐
      ▼                 ▼                 ▼
 Clause Detection   Risk Analysis   Semantic Search
      │                 │                 │
      └─────────────────┼─────────────────┘
                        ▼
                Google Gemini AI
                        │
        ┌───────────────┼────────────────┐
        ▼               ▼                ▼
 Executive Summary  AI Suggestions   AI Chat
                        │
                        ▼
                JSON Response
                        │
                        ▼
              React Dashboard UI
```

---

# 🔄 Solution Flow Diagram

```text
                 ┌─────────────────────┐
                 │   Upload PDF File   │
                 └──────────┬──────────┘
                            │
                            ▼
              ┌─────────────────────────┐
              │  Extract Text from PDF  │
              └──────────┬──────────────┘
                         │
                         ▼
             ┌──────────────────────────┐
             │ Contract Analyzer Module │
             └──────────┬───────────────┘
                        │
        ┌───────────────┼──────────────────┐
        ▼               ▼                  ▼
 Executive Summary  Clause Detection  Risk Analysis
        │               │                  │
        └───────────────┼──────────────────┘
                        ▼
                 Google Gemini AI
                        │
        ┌───────────────┼────────────────┐
        ▼               ▼                ▼
   AI Suggestions    AI Chat      Semantic Search
                        │
                        ▼
             Display Results on Dashboard
                        │
                        ▼
              Generate CSV Report
```

---

# 🌐 API Endpoints

## Analyze Contract

```
POST /analyze
```

Returns

- Executive Summary
- Risk Score
- Contract Health
- Clauses
- Suggestions

---

## Chat with Contract

```
POST /chat
```

Ask natural language questions about the uploaded contract.

---

## Semantic Search

```
POST /search
```

Returns semantically relevant contract sections.

---

## Generate CSV Report

```
GET /generate-report
```

Generates CSV report.

---

## Download CSV

```
GET /download-report
```

Downloads generated report.

---

# 💡 Design Decisions

- **FastAPI** provides lightweight and high-performance REST APIs.
- **React** enables a responsive single-page user interface.
- **Google Gemini AI** powers contract summarization, AI suggestions, and conversational chat.
- **Sentence Transformers** allow semantic search based on contextual similarity instead of exact keywords.
- **Modular architecture** separates preprocessing, AI analysis, search, reporting, and chat services, making the application maintainable and scalable.

---

# 🚀 Future Enhancements

- Multi-contract comparison
- OCR support for scanned contracts
- Contract version comparison
- User Authentication
- Cloud Storage Integration
- Dashboard Analytics
- AWS Deployment

---



# 👨‍💻 Author

**Anannya Bhati**

B.Tech Computer Science Engineering

VIT Bhopal University

GitHub: https://github.com/Anannyaa15

LinkedIn: https://www.linkedin.com/in/anannyabhati

---
