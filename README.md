# 🤖 AI Trading Assistant

AI-powered trading analysis backend designed to identify market patterns, assist decision-making, and evolve into a multi-agent intelligent trading system.

---

## 📌 Overview

This project is a modular backend system built with **Clean Architecture** and a **Pipeline Pattern**, designed to:

- Analyze market data (initially via CSV)
- Identify patterns and trading opportunities
- Integrate with LLMs (via Ollama or other providers)
- Support multi-asset and multi-timeframe analysis
- Evolve into a fully autonomous trading assistant

---

## 🏗️ Architecture

The project follows a layered architecture:

```id="3u5lp0"
backend/
│
├── data/                       # Raw datasets (CSV, etc.)
│
├── src/
│   │   main.py                 # FastAPI entrypoint
│   │
│   ├── application/            # Business orchestration layer
│   │   ├── agents/             # (future) AI agents
│   │   ├── builders/           # Context builders
│   │   └── pipeline/           # Analysis pipeline
│   │       └── analysis_pipeline.py
│   │
│   ├── config/                 # Configuration
│   │   ├── settings.py
│   │   └── trading_config.py
│   │
│   ├── core/                   # Domain layer (future)
│   │   ├── entities/
│   │   ├── interfaces/
│   │   └── services/
│   │
│   ├── infrastructure/         # External integrations (future)
│   │   ├── data/
│   │   ├── indicators/
│   │   └── llm/
│   │
│   └── interfaces/             # API layer
│       ├── routes.py
│       └── schemas.py
```

---

## 🚀 Current Features

- ✅ FastAPI backend running
- ✅ `/analyze` endpoint
- ✅ Pipeline-based processing
- ✅ Strong typing with `TypedDict`
- ✅ Input validation using Pydantic
- ✅ Context Builder pattern
- ✅ Clean and scalable architecture

---

## 🔄 How It Works

### 1. API Request

```http
POST /analyze
```

```json
{
  "asset": "EURUSD",
  "timeframe": "M5"
}
```

---

### 2. Context Builder

Transforms API input into a structured pipeline context:

```python
{
  "input": {
    "asset": "EURUSD",
    "timeframe": "M5"
  }
}
```

---

### 3. Analysis Pipeline

Pipeline executes sequential steps:

1. Load input
2. Run analysis (currently mocked)

---

### 4. Response

```json
{
  "input": {
    "asset": "EURUSD",
    "timeframe": "M5"
  },
  "asset": "EURUSD",
  "timeframe": "M5",
  "analysis": {
    "market_condition": "range",
    "volatility": "low",
    "message": "Initial pipeline working"
  }
}
```

---

## 🧠 Design Principles

- **Modularity** — components are fully decoupled
- **Scalability** — designed for multi-agent systems
- **Strong typing** — safer and maintainable code
- **Separation of concerns** — each layer has a clear responsibility
- **Extensibility** — plug new data sources, indicators, and models easily

---

## 🧱 Key Components

### 🔹 Pipeline

Implements a step-based processing system:

```python
PipelineStep = Callable[[PipelineContext], PipelineContext]
```

Each step:

- Receives a context
- Returns updated context

---

### 🔹 Context Builder

Responsible for transforming external input into internal structure:

```python
def build_context(payload: AnalyzeRequest) -> PipelineContext
```

---

### 🔹 API Layer

- Built with FastAPI
- Uses Pydantic for validation
- Fully documented via Swagger

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/ai-trading-assistant.git
cd ai-trading-assistant/backend
```

---

### 2. Create virtual environment

```bash
python -m venv .venv
source .venv/bin/activate   # Linux / Mac
.venv\Scripts\activate      # Windows
```

---

### 3. Install dependencies

```bash
pip install fastapi uvicorn python-dotenv
```

---

### 4. Run the server

```bash
uvicorn src.main:app --reload
```

---

### 5. Access API docs

👉 http://127.0.0.1:8000/docs

---

## 📊 Next Steps (Roadmap)

### 🔥 Phase 1 — Data Layer

- [ ] CSV Loader (OHLC data)
- [ ] Data validation
- [ ] Standard candle structure

### 📈 Phase 2 — Indicators

- [ ] SMA / EMA
- [ ] Volatility metrics
- [ ] Feature extraction

### 🤖 Phase 3 — AI Integration

- [ ] Ollama integration
- [ ] Pattern recognition via LLM
- [ ] Signal interpretation

### 🧠 Phase 4 — Strategy Engine

- [ ] Entry/exit optimization
- [ ] Risk management
- [ ] Backtesting

---

## 🧪 Testing

(Planned)

- Unit tests for pipeline steps
- Integration tests for API
- Data validation tests

---

## 📌 Notes

- The project is in early stage but built with production-ready architecture
- Focus is on incremental evolution, not premature optimization
- Designed to support future integration with trading platforms (MT4/MT5)

---

## 🤝 Contributing

Contributions, ideas, and improvements are welcome.

---

## 📄 License

MIT License
