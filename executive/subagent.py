from pydantic import BaseModel
from typing import Optional
from google.adk.agents.llm_agent import LlmAgent
from google.adk.tools import google_search
from .prompt import TRAVEL_RESEARCH_AGENT_INSTRUCTION, FLIGHT_SEARCH_INSTRUCTION, HOTEL_SEARCH_INSTRUCTION, SUMMARY_AGENT_INSTRUCTION
from .tools import flight_search, hotel_search

class UserProfile(BaseModel):
    name: str
    current_currentry : str
    destination_of_travel : str
    city_of_destination : str
    Nationality: str
    Occupation: Optional[str] = None
    Budget: Optional[int] = None

class FlightSearchInput(BaseModel):
    """Input schema for flight search - matches SerpAPI requirements"""
    departure_id: str  # IATA code (e.g., 'BJL', 'LHR')
    arrival_id: str    # IATA code (e.g., 'LHR', 'CDG')
    outbound_date: str = "2026-05-02"  # YYYY-MM-DD format

class HotelSearchInput(BaseModel):
    """Input schema for hotel search - matches SerpAPI requirements"""
    q: str  # Destination name (e.g., 'Lisbon', 'London')
    check_in_date: str = "2026-05-01"  # Check-in date YYYY-MM-DD
    check_out_date: str = "2026-05-02"  # Check-out date YYYY-MM-DD

travel_agent_researcher = LlmAgent(
    model='gemini-2.5-flash',
    name='travel_agent_researcher',
    description='An Agent that help customers on what they need to documents they need to travel to desitnation country ',
    instruction=TRAVEL_RESEARCH_AGENT_INSTRUCTION,
    input_schema=UserProfile,
    tools=[google_search],
    output_key='research_findings',
)


flight_agent = LlmAgent(
    model='gemini-2.5-flash',
    name='flight_search_agent',
    description='Search for flights between two cities',
    instruction=FLIGHT_SEARCH_INSTRUCTION,
    input_schema=FlightSearchInput,
    tools=[flight_search],
    output_key='flight_options',
)

hotel_agent = LlmAgent(
    model='gemini-2.5-flash',
    name='hotel_search_agent',
    description='Search for hotels in a destination',
    instruction=HOTEL_SEARCH_INSTRUCTION,
    input_schema=HotelSearchInput,
    tools=[hotel_search],
    output_key='hotel_options',
)

summary_agent = LlmAgent(
    model='gemini-2.5-flash',
    name='summary_agent',
    instruction=SUMMARY_AGENT_INSTRUCTION,
    output_key='final_itinerary',
)