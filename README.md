LangSmith StoryCrafter
======================

Overview
--------
LangSmith StoryCrafter is an interactive AI-powered story generator built with Streamlit, LangChain, and Google Gemini.
It not only creates creative stories based on your characters but also uses LangSmith tracing to visualize the AI’s reasoning process.

You can:
- Enter characters and details
- Generate AI stories instantly
- See the AI’s recognized intent and thinking steps
- Track the whole process in LangSmith Dashboard

Features
--------
- Character-based story creation
- Intent recognition — Understands what the user wants
- AI thinking steps — Shows how the AI plans the story
- LangSmith integration — Trace and debug prompts easily
- Google Gemini API for high-quality generation

Project Structure
-----------------
LangSmith-StoryCrafter/
│
├── app.py               # Streamlit frontend
├── backend.py           # LangChain & Gemini logic
├── config.py            # Loads environment variables
├── .env                 # API keys and config
├── requirements.txt     # Project dependencies
└── README.txt           # This file

Setup Instructions
------------------
1. Clone the repository
   git clone https://github.com/yourusername/langsmith-storycrafter.git
   cd langsmith-storycrafter

2. Create and activate virtual environment
   python -m venv .venv
   source .venv/bin/activate      # Mac/Linux
   .venv\Scripts\activate         # Windows

3. Install dependencies
   pip install -r requirements.txt

4. Set up environment variables
   Create a .env file in the project root:
   GEMINI_API_KEY=your_gemini_api_key_here
   LANGCHAIN_API_KEY=your_langsmith_api_key_here
   LANGCHAIN_TRACING_V2=true
   LANGCHAIN_PROJECT="LangSmith StoryCrafter"

5. Run the app
   streamlit run app.py

Usage
-----
1. Enter your characters and story details in the text area.
2. Click "Generate Story".
3. View the AI-generated story, recognized intent, and thinking steps.
4. Check LangSmith dashboard for detailed tracing.

Dependencies
------------
- streamlit
- python-dotenv
- langchain
- langchain-core
- langsmith
- langchain-google-genai

License
-------
MIT License – You are free to use and modify this project.
