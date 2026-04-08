# 🚀 LogWatch — Log Monitoring & Alerting System

LogWatch is an event-driven backend system designed to collect, process, and analyze application logs in real-time, and trigger alerts based on configurable rules.

This project demonstrates modern backend architecture using FastAPI, background workers, and event streaming concepts.

---

## 🧠 What Problem It Solves

Modern applications generate large volumes of logs:

* Errors
* Warnings
* System events

Without proper monitoring:

* Issues go unnoticed
* Debugging becomes difficult
* No real-time visibility

LogWatch solves this by:

* Centralizing logs
* Processing them asynchronously
* Detecting anomalies
* Triggering alerts

---

## ⚙️ Features

* 📥 Log ingestion API
* 🧠 Rule-based alerting system
* ⚡ Background processing (Celery)
* 📊 Analytics endpoints
* 🧵 Event-driven architecture (Kafka-ready)
* 🗂️ Structured log storage (PostgreSQL)
* 🔁 Retry & async job handling

---

## 🏗️ Architecture

```
Client/App
    ↓
FastAPI (Log Ingestion API)
    ↓
Queue / Kafka
    ↓
Worker (Celery / Consumer)
    ↓
PostgreSQL
    ↓
Alert Engine
```

---

## 📂 Project Structure

```
app/
├── main.py
├── core/
├── models/
├── schemas/
├── api/
├── services/
├── workers/
├── utils/
```

---

## 🗄️ Database Schema

### Logs Table

* service
* level (INFO, ERROR, etc.)
* message
* timestamp

### Alerts Table

* service
* alert_type
* message
* status

### Alert Rules

* condition (JSON)
* threshold
* time window

---

## 📡 API Endpoints

### ➤ Ingest Logs

```
POST /logs
```

```json
{
  "service": "payment",
  "level": "ERROR",
  "message": "payment failed"
}
```

---

### ➤ Get Logs

```
GET /logs
```

---

### ➤ Alerts

```
GET /alerts
```

---

### ➤ Create Rule

```
POST /rules
```

---

## 🚀 Getting Started

### 1. Clone the repo

```
git clone https://github.com/your-username/logwatch.git
cd logwatch
```

---

### 2. Create virtual environment

```
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

---

### 3. Install dependencies

```
pip install -r requirements.txt
```

---

### 4. Setup database

Update `.env` or config with your PostgreSQL URL.

---

### 5. Run FastAPI

```
uvicorn app.main:app --reload
```

---

### 6. Run Celery worker

```
celery -A app.workers.celery_app worker --loglevel=info
```

---

## 🔄 Future Improvements

* Kafka integration for streaming logs
* Real-time dashboards
* Email/SMS alert notifications
* Role-based access control
* Distributed tracing

---

## 🧪 Use Cases

* Application monitoring
* Debugging production issues
* Internal analytics systems
* DevOps observability tools

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repo
2. Create a feature branch
3. Commit your changes
4. Open a Pull Request

---

## 📜 License

This project is licensed under the MIT License.

---

## 💡 Author

Built as a learning project to understand real-world backend architecture:

* FastAPI
* Async processing
* Job queues
* Event-driven systems

---

⭐ If you find this useful, consider starring the repo!
