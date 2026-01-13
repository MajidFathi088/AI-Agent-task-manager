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

@tool
def show_tasks():
    """Show all tasks.
    Use it when the user wants to see all tasks"""
    result_paginator = todoist_api.get_tasks()
    tasks = []
    for task_list in result_paginator:
        for task in task_list:
            tasks.append(task.content)
    return tasks

tools = [add_task, show_tasks]

llm = ChatGoogleGenerativeAI(
    model='gemini-2.5-flash',
    google_api_key=gemini_token,
    temperature=0.3
)

system_prompt = "You will help the users add tasks and show them all the tasks. Do it in a user friendly way."

prompt = ChatPromptTemplate([
    ("system", system_prompt),
    MessagesPlaceholder("history"),
    ("user", "{input}"),
    (MessagesPlaceholder("agent_scratchpad"))
])

#chain = prompt | llm | StrOutputParser()

agent = create_openai_tools_agent(llm, tools, prompt)
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

history = []
while True:
    user_input = input("You: ")
    response = agent_executor.invoke({"input": user_input, "history": history})
    print(response['output'])
    history.append(HumanMessage(content=user_input))
    history.append(AIMessage(content=response['output']))