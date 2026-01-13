from dotenv import load_dotenv
import os

from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.tools import tool
from langchain.agents import create_openai_tools_agent, AgentExecutor
from pydantic_core.core_schema import model_field
from todoist_api_python.api import TodoistAPI

load_dotenv()

todoist_token = os.getenv('TODOIST_API_KEY')
gemini_token = os.getenv('GEMINI_API_KEY')

todoist_api = TodoistAPI(todoist_token)

@tool
def add_task(task, detail=None):
    """Add a new task to the list.
    Use it when the user wants to add a new task"""
    todoist_api.add_task(content=task,
                         description=detail,)

tools = [add_task]

llm = ChatGoogleGenerativeAI(
    model='gemini-2.5-flash',
    google_api_key=gemini_token,
    temperature=0.3
)

system_prompt = "You will help the user add tasks."
user_input = "add me a task to go to the gym to gain som strength"

prompt = ChatPromptTemplate([
    ("system", system_prompt),
    ("user", user_input),
    (MessagesPlaceholder("agent_scratchpad"))
])

#chain = prompt | llm | StrOutputParser()

agent = create_openai_tools_agent(llm, tools, prompt)
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

#response = chain.invoke({"input": user_input})
response = agent_executor.invoke({"input": user_input})

print(response['output'])