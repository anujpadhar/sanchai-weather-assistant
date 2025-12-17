# Weather Assistant (SanchAI Internship Task)

This project is built as part of the SanchAI Analytics Internship Technical Assessment.

The goal of the task was to build a simple web application where a user can ask about the weather of a city, and the backend uses an LLM with a tool to fetch the weather information.

---

## What this project does

- User types a message like “What’s the weather in Mumbai?”
- The frontend sends this message to the backend
- Backend uses a LangChain agent
- The agent decides whether to call a weather tool
- Weather data is fetched from OpenWeather API
- Final response is returned and shown on the UI

---

## Tech Stack Used

Frontend:
- React (Create React App)
- JavaScript
- Fetch API

Backend:
- Python 3.11
- FastAPI
- LangChain
- OpenRouter (LLM provider)
- OpenWeatherMap API

---

## Project Structure

sanchai-weather-assistant/
├── backend/
│   ├── main.py        # FastAPI app
│   ├── agent.py       # LangChain agent logic
│   ├── tools/
│   │   └── weather.py # Weather tool
│   ├── .env
│   └── requirements.txt
│
├── frontend/
│   └── src/App.js     # React UI
│
└── README.md

---

## How it works

1. Frontend sends user message to /chat API
2. FastAPI receives the request
3. LangChain agent processes the query
4. If the query is about weather, the agent calls the weather tool
5. Weather tool fetches data from OpenWeather API
6. Agent returns a readable response
7. Frontend displays the response

---

## How to run the project

Backend setup:

cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

Create a .env file inside backend folder:

OPENROUTER_API_KEY=your_openrouter_key
OPENWEATHER_API_KEY=your_openweather_key

Run backend:

uvicorn main:app --reload

Backend runs on:
http://127.0.0.1:8000

---

Frontend setup:

cd frontend
npm install
npm start

Frontend runs on:
http://localhost:3000

---

## Example

Input:
What's the weather in Mumbai?

Output:
It’s 28°C with haze in Mumbai.

(Note: OpenWeather free API may sometimes be unavailable due to rate limits.)

---

## Notes

- CORS is enabled to allow frontend-backend communication
- Tool errors are handled gracefully
- Focus is on backend logic and agent behavior, not UI design

---

## Author

Anuj Padhar  
B.Tech – Information Technology  
Internship Applicant – SanchAI Analytics

---

## Submission

GitHub repository access has been shared with:

pyaf
