# Celery Background Worker for FastAPI

This repository contains a **Celery-based background worker** designed to handle asynchronous and long‑running tasks for a FastAPI application. The worker is fully decoupled from the main API service and focuses primarily on **email delivery and user verification workflows**.

This setup reflects a **production‑style architecture**.

---

## 🚀 Features

* Asynchronous background task processing using **Celery**
* Clean separation between **FastAPI API** and **worker service**
* Email sending handled outside request–response cycle
* User email verification flow
* Token generation and validation using **itsdangerous**
* Email delivery via **Resend API**
* Retry support and fault tolerance via Celery
* Scalable and extensible task design

---

## 🧱 Architecture Overview

```text
FastAPI App ──► Message Broker ──► Celery Worker ──► External Services
     │                                    │
     │                                    └── Resend (Email API)
     │
     └── Handles HTTP requests only
```

* **FastAPI App**: Handles HTTP requests, authentication, and business logic
* **Message Broker**: Redis (or RabbitMQ) used to queue background jobs
* **Celery Worker**: Executes background tasks such as email sending
* **External Services**: Resend API for transactional emails

---

## 🛠️ Tech Stack

* **Python**
* **Celery** – background task processing
* **Redis** (or RabbitMQ) – message broker
* **FastAPI** – main backend service
* **itsdangerous** – secure timed token generation
* **Resend API** – email delivery

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/celery-worker.git
cd celery-worker
```

### 2️⃣ Create and Activate Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\\Scripts\\activate     # Windows
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Environment Variables

Create a `.env` file and configure the following:

```env
REDIS_HOST=localhost
REDIS_PORT=6379
REDIS_DB=0
REDIS_PASSWORD=your Redis password
REDIS_USERNAME=default
RABBITMQ_USERNAME=guest
RABBITMQ_PASSWORD=guest
RABBITMQ_HOST=localhost
RABBITMQ_PORT=5672
RABBITMQ_DB=""
RESEND_API_KEY=your_resend_api_key
MAIL_FROM="app_name <noreply@your_domain>"
B2_APP_KEY_ID=your_S3_key_id
B2_APP_KEY=your_S3_api_key
B2_BUCKET=bucket_name
B2_S3_ENDPOINT=your_S3_endpoint
```

---

## ▶️ Running the Worker

Ensure Redis (or your chosen broker) is running, then start the worker:

```bash
celery -A src.background_worker.celery_task:app worker --loglevel=info
```

The worker will now listen for incoming tasks from the FastAPI application.

---

## 🔁 Task Example

Typical tasks handled by this worker include:

* Sending verification emails
* Resending verification emails
* Other future async tasks (notifications, reports, cleanup jobs)

---

## 📈 Why Celery?

Celery was chosen over FastAPI `BackgroundTasks` because:

* Tasks may be **long‑running**
* Needs **retry logic** and fault tolerance
* Worker must scale independently
* Tasks should survive API restarts

---

## 🔒 Security Considerations

* Tokens are **time‑limited**
* Sensitive keys are stored in environment variables
* No email logic or secrets are exposed to clients

---

## 🧩 Future Improvements

* Add task retry policies and dead-letter queues
* Add monitoring (Flower / Prometheus)
* Add structured logging
* Add additional async tasks (SMS, push notifications)

---

## 👤 Author

**Faruq Alabi Bashir**
Backend Software Engineer
GitHub: [https://github.com/MR-RITZY](https://github.com/MR-RITZY)

If you are integrating this worker with a FastAPI backend, ensure both services share compatible task schemas and environment configuration.
