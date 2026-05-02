#

from google.adk.agents import Agent, LlmAgent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.adk.tools.agent_tool import AgentTool
from google.genai import types
from .subagent import travel_agent_researcher, flight_agent, hotel_agent, summary_agent
from .prompt import ROOT_AGENT_INSTRUCTION

APP_NAME = "travel_agent"
USER_ID = "user1234"
SESSION_ID = "1234"

# Root agent that orchestrates all sub-agents
root_agent = LlmAgent(
    model='gemini-2.5-flash',
    name='root_agent',
    description='Intelligent travel planning assistant that routes requests to specialized agents',
    instruction=ROOT_AGENT_INSTRUCTION,
    sub_agents=[travel_agent_researcher, flight_agent, hotel_agent, summary_agent],
)

# Session and Runner setup
# async def setup_session_and_runner():
#     """Setup session service and runner for agent interaction"""
#     session_service = InMemorySessionService()
#     session = await session_service.create_session(app_name=APP_NAME, user_id=USER_ID, session_id=SESSION_ID)
#     runner = Runner(agent=root_agent, app_name=APP_NAME, session_service=session_service)
#     return session, runner


# # Agent interaction with async events
# async def call_agent_async(query):
#     """
#     Call the root agent with a query and stream events
    
#     Args:
#         query: User's travel-related query
#     """
#     content = types.Content(role='user', parts=[types.Part(text=query)])
#     session, runner = await setup_session_and_runner()
#     events = runner.run_async(user_id=USER_ID, session_id=SESSION_ID, new_message=content)

#     async for event in events:
#         if event.is_final_response():
#             final_response = event.content.parts[0].text
#             print("Agent Response: ", final_response)
