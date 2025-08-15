Agentic Blog Generator

An AI-powered blog generator that creates well-structured blog posts based on any topic you provide — using Groq API for text generation and Tavily API for search context.

This app allows you to:

Enter a topic

Generate SEO-friendly title suggestions

Generate complete blog content

View and edit your generated blog instantly

🚀 Features

Topic-based AI blog creation

Automatic title suggestions

SEO-ready content

Fast response times (Groq API inference)

Relevant search context (Tavily API integration)


Structure

blog_Generation/
│
├── main.py               # FastAPI backend entry point
├── requirements.txt      # Python dependencies
├── README.md             # Project documentation
├── .gitignore            # Ignore sensitive files (.env, __pycache__)
│
├── templates/
│   └── index.html         # Frontend HTML for the UI
│
├── static/
│   ├── styles.css         # Styling for the UI
│   └── script.js          # Client-side logic
│
├── services/
│   ├── groq_service.py    # Handles Groq API requests for text generation
│   └── tavily_service.py  # Handles Tavily API requests for search results
│
├── utils/
│   ├── prompts.py         # Contains prompt templates for AI
│   └── formatters.py      # Formats AI output for blog content
│
└── .env.example           # Example of environment variables


Setup Instructions
1️⃣ Clone the repository
git clone https://github.com/c-j636/Agentic_blog_generator.git
cd Agentic_blog_generator

2️⃣ Install dependencies
pip install -r requirements.txt

3️⃣ Configure API keys

Create a .env file (do NOT commit this file to GitHub):

GROQ_API_KEY=your_groq_key_here
TAVILY_API_KEY=your_tavily_key_here


🔹 Groq API — Get your key here
🔹 Tavily API — Get your key here

▶️ Running the App
uvicorn main:app --reload --port 8000


Visit: http://127.0.0.1:8000
