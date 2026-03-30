# 📊 Data Directory

This directory is responsible for storing all data used by the **AI Trading Assistant**.

It is structured to support multiple data formats while keeping the repository clean and lightweight.

---

## 📁 Structure

```
data/
│
├── csv/    # Market data (OHLC, ticks, etc.)
├── json/   # Structured data (APIs, processed outputs)
├── txt/    # Raw or auxiliary text data
├── xml/    # External structured data sources
├── md/     # Documentation or data-related notes
```

---

## 🚫 Version Control Rules

To avoid unnecessary repository bloat and ensure security, most data files are **ignored by Git**.

The following patterns are defined in `.gitignore`:

```
# Data files
data/csv/*.csv
data/md/*.md
data/json/*.json
data/txt/*.txt
data/xml/*.xml
```

---

## ⚠️ Important Notes

- Data files are **not versioned** by default
- This keeps the repository:
  - lightweight
  - fast to clone
  - secure (no sensitive data exposure)

---

## 📌 Expected Usage

### 🔹 CSV (Primary Data Source)

Used for market data such as:

- OHLC candles
- Tick data
- Historical datasets

**Example:**

```
EURUSD_M5.csv
```

**Expected format:**

```
time,open,high,low,close
```

---

### 🔹 JSON

Used for:

- Processed data
- API responses
- Intermediate pipeline outputs

---

### 🔹 TXT

Used for:

- Logs
- Raw extracted data
- Temporary processing files

---

### 🔹 XML

Used for:

- External integrations
- Legacy systems
- Structured data imports

---

### 🔹 MD

Used for:

- Notes about datasets
- Data documentation
- Analysis descriptions

---

## 🧠 Best Practices

- Keep only **essential files** tracked in Git
- Store large datasets externally if needed
- Use this folder as a **local data workspace**
- Maintain consistent naming conventions

---

## 🚀 Future Improvements

- Data validation layer
- Automated dataset ingestion
- Integration with data providers
- Versioned datasets (optional strategy)

---

## 📎 Summary

This directory is designed to:

- Support multiple data formats
- Keep the repository clean
- Enable scalable data processing pipelines
