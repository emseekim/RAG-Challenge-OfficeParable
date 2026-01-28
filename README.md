# 🏢 RAG Challenge: Office Parable Edition

> **천하제일 RAG 대회** - "오피스 잔혹 동화: 신입사원 민수" 기반 지능형 질의응답 시스템

[![Score](https://img.shields.io/badge/Score-12.0%2F20.0-blue)]()
[![Accuracy](https://img.shields.io/badge/Accuracy-60%25-green)]()
[![Python](https://img.shields.io/badge/Python-3.11-yellow)]()

---

## 🎯 Project Overview

어린왕자를 패러디한 한국 IT 업계 풍자 소설 "신입사원 민수"를 RAG(Retrieval-Augmented Generation) 시스템으로 구현한 프로젝트입니다.

### 📊 Performance Metrics
- **최종 점수**: 12.0 / 20.0
- **정답률**: 60% (12/20)
- **완벽 정답**: 7문제
- **부분 정답**: 10문제

---

## 🛠️ Tech Stack

| Category | Technology |
|----------|-----------|
| LLM | OpenAI GPT-4o-mini |
| Framework | LangChain |
| Vector DB | FAISS |
| Keyword Search | BM25 |
| Embeddings | text-embedding-3-small |
| Monitoring | LangFuse |

---

## 🏗️ System Architecture
```
📄 PDF Document
    ↓
🔪 Text Splitter (800 chars, 100 overlap)
    ↓
🔀 Ensemble Retriever
    ├── BM25 (keyword search)
    └── FAISS (semantic search)
    ↓
🤖 GPT-4o-mini
    ↓
💬 Answer
```

### Key Features
- **Dual Retrieval**: BM25 + FAISS 앙상블로 키워드/의미 검색 동시 활용
- **Optimized Chunking**: 800자 청크 + 100자 오버랩으로 문맥 보존
- **Smart Prompting**: 핵심 키워드 추출 및 정확한 답변 생성

---

## 🚀 Quick Start

### Prerequisites
```bash
Python 3.11+
OpenAI API Key
```

### Installation
```bash
# Clone repository
git clone https://github.com/emseekim/RAG-Challenge-OfficeParable.git
cd RAG-Challenge-OfficeParable

# Install dependencies
pip install -r requirements.txt

# Set environment variables
echo "OPENAI_API_KEY=your_key_here" > .env
```

### Run
```bash
python src/main.py
```

---

## 📈 Performance Analysis

### ✅ Perfect Scores (1.0)
1. 이야기 제목
6. 부서 코드명
9. 근무 방식 (칼퇴)
15. 재무팀장 특성
17. 헤드헌터 비유
19-20. 정보 부재 판단

### 🔄 Partial Scores (0.5)
- 대부분 핵심 키워드는 맞추나 완전한 표현 미흡

### ❌ Improvement Needed (0.0)
- 처음 등장 장소, 첫 요구사항 등 구체적 디테일

---

## 🎓 Lessons Learned

1. **청크 크기 최적화**: 800자가 문맥 보존과 검색 정확도의 균형점
2. **프롬프트 엔지니어링**: "핵심 단어 그대로 사용" 지시가 효과적
3. **앙상블 검색**: BM25 + FAISS 조합이 단일 방식보다 우수

---

## 📂 Project Structure
```
RAG-Challenge-OfficeParable/
├── src/
│   ├── config.py          # 설정값
│   ├── data_loader.py     # PDF 로딩 & 청킹
│   ├── retriever.py       # 앙상블 검색기
│   ├── rag_chain.py       # RAG 체인 구성
│   └── main.py            # 메인 실행
├── data/
│   └── 신입사원민수.pdf
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🔮 Future Work

- [ ] Parent Document Retriever 도입
- [ ] Re-ranking 시스템 추가
- [ ] Hybrid Search 가중치 최적화
- [ ] Few-shot Prompting 실험

---

## 👨‍💻 Author

**# 🏢 RAG Challenge: Office Parable Edition

> **천하제일 RAG 대회** - "오피스 잔혹 동화: 신입사원 민수" 기반 지능형 질의응답 시스템

[![Score](https://img.shields.io/badge/Score-12.0%2F20.0-blue)]()
[![Accuracy](https://img.shields.io/badge/Accuracy-60%25-green)]()
[![Python](https://img.shields.io/badge/Python-3.11-yellow)]()

---

## 🎯 Project Overview

어린왕자를 패러디한 한국 IT 업계 풍자 소설 "신입사원 민수"를 RAG(Retrieval-Augmented Generation) 시스템으로 구현한 프로젝트입니다.

### 📊 Performance Metrics
- **최종 점수**: 12.0 / 20.0
- **정답률**: 60% (12/20)
- **완벽 정답**: 7문제
- **부분 정답**: 10문제

---

## 🛠️ Tech Stack

| Category | Technology |
|----------|-----------|
| LLM | OpenAI GPT-4o-mini |
| Framework | LangChain |
| Vector DB | FAISS |
| Keyword Search | BM25 |
| Embeddings | text-embedding-3-small |
| Monitoring | LangFuse |

---

## 🏗️ System Architecture
```
📄 PDF Document
    ↓
🔪 Text Splitter (800 chars, 100 overlap)
    ↓
🔀 Ensemble Retriever
    ├── BM25 (keyword search)
    └── FAISS (semantic search)
    ↓
🤖 GPT-4o-mini
    ↓
💬 Answer
```

### Key Features
- **Dual Retrieval**: BM25 + FAISS 앙상블로 키워드/의미 검색 동시 활용
- **Optimized Chunking**: 800자 청크 + 100자 오버랩으로 문맥 보존
- **Smart Prompting**: 핵심 키워드 추출 및 정확한 답변 생성

---

## 🚀 Quick Start

### Prerequisites
```bash
Python 3.11+
OpenAI API Key
```

### Installation
```bash
# Clone repository
git clone https://github.com/emseekim/RAG-Challenge-OfficeParable.git
cd RAG-Challenge-OfficeParable

# Install dependencies
pip install -r requirements.txt

# Set environment variables
echo "OPENAI_API_KEY=your_key_here" > .env
```

### Run
```bash
python src/main.py
```

---

## 📈 Performance Analysis

### ✅ Perfect Scores (1.0)
1. 이야기 제목
6. 부서 코드명
9. 근무 방식 (칼퇴)
15. 재무팀장 특성
17. 헤드헌터 비유
19-20. 정보 부재 판단

### 🔄 Partial Scores (0.5)
- 대부분 핵심 키워드는 맞추나 완전한 표현 미흡

### ❌ Improvement Needed (0.0)
- 처음 등장 장소, 첫 요구사항 등 구체적 디테일

---

## 🎓 Lessons Learned

1. **청크 크기 최적화**: 800자가 문맥 보존과 검색 정확도의 균형점
2. **프롬프트 엔지니어링**: "핵심 단어 그대로 사용" 지시가 효과적
3. **앙상블 검색**: BM25 + FAISS 조합이 단일 방식보다 우수

---

## 📂 Project Structure
```
RAG-Challenge-OfficeParable/
├── src/
│   ├── config.py          # 설정값
│   ├── data_loader.py     # PDF 로딩 & 청킹
│   ├── retriever.py       # 앙상블 검색기
│   ├── rag_chain.py       # RAG 체인 구성
│   └── main.py            # 메인 실행
├── data/
│   └── 신입사원민수.pdf
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🔮 Future Work

- [ ] Parent Document Retriever 도입
- [ ] Re-ranking 시스템 추가
- [ ] Hybrid Search 가중치 최적화
- [ ] Few-shot Prompting 실험

---

## 👨‍💻 Author

**emseekim**
- GitHub: [@emseekim](https://github.com/emseekim)

---

## 📄 License

This project is created for educational purposes.

---

<div align="center">
Made with ❤️ for RAG Challenge 2025
</div>**
- GitHub: [@emseekim](https://github.com/emseekim)

---

## 📄 License

This project is created for educational purposes.

---

<div align="center">
Made with ❤️ for RAG Challenge 2025
</div>
