# 🚀 AI Chatbot REST API — FastAPI Backend

> My first production-style backend project.  
> Moving from Streamlit apps to a real REST API architecture using FastAPI.
>
> **Day 17 of my 4-Month AI Engineering Journey**

---

# 📌 Overview

This project is a production-style AI chatbot backend built using **FastAPI**.

Instead of combining UI and AI logic inside a single Streamlit app, this project separates responsibilities properly:

- **Backend** → Handles AI processing, APIs, conversation state
- **Frontend** → Any website/mobile app/client can connect to it

The API receives messages, sends them to **Groq's LLaMA 3.3 70B model**, stores conversation history, and returns AI responses in JSON format.

It also includes:
- Interactive API documentation
- Health check endpoints
- Conversation history management
- Clean REST architecture

---

# 🌱 Why I Built This

Until now, most of my projects used Streamlit for everything:
- UI
- AI logic
- State management

That works for prototypes, but real-world AI systems are built differently.

Modern products separate:
- **Frontend** → User interface
- **Backend API** → Business logic & AI processing

This project was built to learn:
- REST APIs
- Backend architecture
- API endpoints
- Request/response handling
- State management
- Production-style project structure

---

# 💭 Project Thought Process

To simulate a real chatbot backend, I needed endpoints that could:

| Need | API Method |
|---|---|
| Check if server is alive | `GET` |
| Send user message | `POST` |
| Fetch conversation history | `GET` |
| Reset conversation | `DELETE` |

This led to building a clean REST API with predictable routes.

---

# 🛠️ Features

✅ AI Chat Endpoint using Groq API  
✅ FastAPI REST Backend  
✅ Conversation History Storage  
✅ JSON-based Responses  
✅ Interactive Swagger Documentation  
✅ Health Check Endpoint  
✅ Clear Chat History Endpoint  
✅ Environment Variable Security using `.env`  
✅ Production-style Backend Structure  

---

# ⚙️ Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Core Programming Language |
| FastAPI | REST API Framework |
| Uvicorn | ASGI Server |
| Pydantic | Request Validation |
| Groq API | LLM Response Generation |
| LLaMA 3.3 70B | AI Model |
| python-dotenv | Environment Variables |

---

# 📂 Project Structure

```bash
day17-fastapi-backend/
│
├── main.py
├── requirements.txt
├── .env
├── README.md
│
└── __pycache__/
```

---

# 🚀 How To Run Locally

## 1️⃣ Clone Repository

```bash
https://github.com/PrashikSawant/AI-Chatbot-REST-API-using-FastAPI-Backend

cd day17-fastapi-backend
```

---

## 2️⃣ Create Virtual Environment (Recommended)

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Mac/Linux

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4️⃣ Create `.env` File

Create a `.env` file in the root directory.

```env
GROQ_API_KEY=your_groq_api_key_here
```

Get your API key from:

https://groq.com

---

## 5️⃣ Run FastAPI Server

```bash
uvicorn main:app --reload
```

Server will start at:

```bash
http://127.0.0.1:8000
```

---

# 📘 Interactive API Documentation

FastAPI automatically generates Swagger UI documentation.

Open:

```bash
http://127.0.0.1:8000/docs
```

You can:
- Test endpoints
- Send requests
- View schemas
- Debug APIs

---

# 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Confirms API is running |
| `GET` | `/health` | Health check endpoint |
| `POST` | `/chat` | Send message and receive AI response |
| `GET` | `/history` | View chat history |
| `DELETE` | `/history` | Clear chat history |

---

# 📥 Example API Usage

## POST `/chat`

### Request

```json
{
  "message": "Hello AI!"
}
```

### Response

```json
{
  "reply": "Hello! How can I help you today?"
}
```

---

# 🧠 How It Works

1. User sends a message to `/chat`
2. FastAPI receives the request
3. Message is validated using Pydantic
4. Request is sent to Groq's LLaMA model
5. AI generates a response
6. Response is stored in memory
7. JSON response is returned to the client

---

# 📚 Key Concepts Learned

This project helped me understand:

- REST API architecture
- HTTP methods (`GET`, `POST`, `DELETE`)
- FastAPI fundamentals
- Request/response lifecycle
- Pydantic validation
- Environment variable management
- AI API integration
- Backend vs Frontend separation
- Stateful conversations
- Production-style project organization

---

# 🔒 Environment Variables

Never hardcode API keys inside source code.

This project uses `.env` files to securely manage secrets.

Example:

```env
GROQ_API_KEY=your_api_key
```

---

# 📈 Future Improvements

## Planned Upgrades

- 🔜 JWT Authentication
- 🔜 Frontend Integration
- 🔜 Database Storage
- 🔜 Redis Memory
- 🔜 Rate Limiting
- 🔜 Usage Analytics
- 🔜 Docker Deployment
- 🔜 Streaming Responses
- 🔜 Multi-user Sessions

---

# 🧪 Testing The API

You can test the API using:

- Swagger UI (`/docs`)
- Postman
- Thunder Client
- Curl
- Frontend Applications

---

# 🌍 Real-World Relevance

This project simulates how modern AI systems are built.

Examples:
- ChatGPT-style backends
- AI SaaS products
- AI customer support systems
- AI mobile applications
- AI web applications

---

# 👨‍💻 About Me

Hi, I'm **Prashik Sawant** — an aspiring **AI Engineer & Data Analyst** currently on a focused 4-month journey to become industry-ready in:

- Generative AI
- FastAPI
- LLM Applications
- AI Engineering
- Data Analytics

I build projects daily and document the learning journey publicly.

## 🔗 Connect With Me

- LinkedIn: https://www.linkedin.com/in/prashik-sawant-ds/
- GitHub: https://github.com/PrashikSawant

---

# ⭐ Repository

If you found this project useful, consider giving it a ⭐ on GitHub.

Repository:
https://github.com/PrashikSawant/AI-Chatbot-REST-API-using-FastAPI-Backend
---

# 📅 Project Status

| Status | Progress |
|---|---|
| Completed | ✅ |
| Started | June 17, 2026 |
| Current Day | Day 17 |

---

# 🏁 Final Note

This project marks an important transition in my journey:

From building simple AI prototypes → to building scalable backend systems.

Small step today. Bigger systems tomorrow. 🚀
