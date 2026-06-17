# 🚀 AI Chatbot REST API — FastAPI Backend

> My first production-style backend. Moved from Streamlit UIs to a 
> real REST API that any frontend, mobile app, or service can connect to.
> Day 17 of my 4-month AI Engineering journey.

---

## 🌱 Why I Built This

Until now, every project had Streamlit doing two jobs at once — 
the brain (AI logic) and the face (UI), tangled together.

Real products separate these. A backend handles logic and data.
A frontend (website, app, anything) talks to that backend.

Day 17 was about learning that separation — and building my first
real API using FastAPI.

---

## 💭 Thought Process

I needed:
- A way to receive a message from any client (POST)
- A way to check if the server is alive (GET)
- A way to see past conversation (GET)
- A way to reset everything (DELETE)

That's exactly how real chat products are structured — separate,
clear, predictable endpoints.

---

## 🛠️ What This Project Does

A REST API backend that:
- Accepts a user message via `/chat`
- Sends it to Groq's LLaMA 3.3 70B model
- Maintains conversation history in memory
- Returns the AI's response as JSON
- Lets you view or clear chat history anytime
- Auto-generates interactive documentation at `/docs`

---

## ⚙️ Tech Stack

| Tool | Purpose |
|---|---|
| Python 3.12 | Core language |
| FastAPI | REST API framework |
| Uvicorn | ASGI server to run FastAPI |
| Pydantic | Data validation |
| Groq API (LLaMA 3.3 70B) | AI response generation |
| python-dotenv | Environment variable management |

---

## 🚀 How to Run Locally

1. Clone the repository
2. Install dependencies
