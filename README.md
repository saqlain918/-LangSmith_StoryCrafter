## LangSmith StoryCrafter

An interactive AI-powered story generator built with Streamlit, LangChain, and Google Gemini. Creates creative stories based on your characters and uses LangSmith tracing to visualize the AI's reasoning process.

## What it does

- Enter characters and story details
- Generate AI stories instantly
- See the AI's recognized intent and thinking steps
- Track the whole process in LangSmith Dashboard
- Visualize AI reasoning with detailed tracing

## Features

- Character-based story creation
- Intent recognition: Understands what the user wants
- AI thinking steps: Shows how the AI plans the story
- LangSmith integration: Trace and debug prompts easily
- Google Gemini API for high-quality generation
- Real-time dashboard monitoring

## Installation

1. Clone the repository:
   ```
   git clone https://github.com/yourusername/langsmith-storycrafter.git
   cd langsmith-storycrafter
   ```

2. Create virtual environment:
   ```
   python -m venv .venv
   source .venv/bin/activate      # Mac/Linux
   .venv\Scripts\activate         # Windows
   ```

3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Set up environment variables:
   Create a `.env` file in the project root:
   ```
   GEMINI_API_KEY=your_gemini_api_key_here
   LANGCHAIN_API_KEY=your_langsmith_api_key_here
   LANGCHAIN_TRACING_V2=true
   LANGCHAIN_PROJECT="LangSmith StoryCrafter"
   ```

5. Run the app:
   ```
   streamlit run app.py
   ```

## How to use

1. Enter your characters and story details in the text area
2. Click "Generate Story"
3. View the AI-generated story, recognized intent, and thinking steps
4. Check LangSmith dashboard for detailed tracing and debugging

## Project Structure

```
LangSmith-StoryCrafter/
├── app.py               # Streamlit frontend
├── backend.py           # LangChain & Gemini logic
├── config.py            # Loads environment variables
├── .env                 # API keys and config
├── requirements.txt     # Project dependencies
└── README.txt           # This file
```

## Dependencies

- streamlit
- python-dotenv
- langchain
- langchain-core
- langsmith
- langchain-google-genai

## Requirements

- Python 3.10+
- Google Gemini API key
- LangSmith API key
- Internet connection

## Notes

- LangSmith provides detailed tracing of AI operations
- Free tiers available for both Gemini and LangSmith APIs
- Dashboard monitoring helps debug and improve prompts
- All AI reasoning steps are tracked and visualized

## Built with

- Python
- Streamlit
- LangChain
- Google Gemini API
- LangSmith
