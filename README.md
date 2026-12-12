# AI Agent Task Manager

A conversational Python CLI agent powered by **LangChain**, **Google Gemini (`gemini-2.5-flash`)**, and the **Todoist API**. Users can chat in natural language to add new tasks (with optional descriptions) and list existing Todoist tasks while keeping multi-turn conversation history.

## Features
- Natural-language task creation via a custom `add_task` tool
- Live task retrieval via a `show_tasks` tool connected to Todoist
- Stateful multi-turn chat loop using LangChain `AgentExecutor` and message history
- Environment-based API key configuration with `python-dotenv`

## Tech Stack
- Python
- LangChain (`langchain`, `langchain-core`, `langchain-google-genai`)
- Google Gemini (`gemini-2.5-flash`)
- Todoist API (`todoist-api-python`)

## Setup & Usage
1. Clone the repository and install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Create a `.env` file in the project root:
   ```env
   GEMINI_API_KEY=your_gemini_api_key
   TODOIST_API_KEY=your_todoist_api_token
   ```
3. Run the agent:
   ```bash
   python main.py
   ```
