import os
import serpapi
from dotenv import load_dotenv
import json

load_dotenv()

api_key = os.getenv('SERPAPI_API_KEY')
client = serpapi.Client(api_key=api_key)

def flight_search(departure_id: str, arrival_id: str, outbound_date: str = "2026-05-02"):
    """
    Search for available flights between two airports.
    
    Args:
        departure_id: IATA airport code for departure city (e.g., 'BJL', 'LHR')
        arrival_id: IATA airport code for arrival city (e.g., 'LHR', 'CDG')
        outbound_date: Flight date in YYYY-MM-DD format (default: 2026-05-02)
    
    Returns:
        dict: Search results containing available flights, prices, and airline information
    """
    try:
        if not departure_id or not arrival_id:
            raise ValueError("Both departure_id and arrival_id are required")
        
        if not outbound_date:
            outbound_date = "2026-05-02"
        
        results = client.search({
            "engine": "google_flights",
            "currency": "USD",
            "type": "2",
            "outbound_date": outbound_date,
            "departure_id": departure_id,
            "arrival_id": arrival_id
        })
        
        # Convert SerpResults to JSON-compatible dict
        if hasattr(results, 'model_dump'):
            results = results.model_dump(mode='json')
        else:
            # Fallback: convert to dict and then to JSON to ensure serialization
            results = json.loads(json.dumps(results, default=str))
        
        # Extract best flights if available
        if isinstance(results, dict) and "best_flights" in results:
            return {"best_flights": results["best_flights"]}
        return results
        
    except ValueError as ve:
        error_msg = f"Invalid input parameters: {str(ve)}"
        print(f"Error in flight_search: {error_msg}")
        return {"error": error_msg}
    except serpapi.exceptions.HTTPError as he:
        error_msg = f"SerpAPI HTTP Error: {str(he)}. Check your departure/arrival airport codes"
        print(f"Error in flight_search: {error_msg}")
        return {"error": error_msg}
    except Exception as e:
        error_msg = f"Unexpected error searching flights: {str(e)}"
        print(f"Error in flight_search: {error_msg}")
        return {"error": error_msg}

def hotel_search(q: str, check_in_date: str = "2026-05-01", check_out_date: str = "2026-05-02"):
    """
    Search for available hotels in a destination.
    
    Args:
        q: Destination city or location name (e.g., 'Lisbon', 'London')
        check_in_date: Check-in date in YYYY-MM-DD format (default: 2026-05-01)
        check_out_date: Check-out date in YYYY-MM-DD format (default: 2026-05-02)
    
    Returns:
        dict: Search results containing available hotels, prices, ratings, and location information
    """
    try:
        if not q:
            raise ValueError("Destination city/location is required")
        
        if not check_in_date:
            check_in_date = "2026-05-01"
        if not check_out_date:
            check_out_date = "2026-05-02"
        
        results = client.search({
            "engine": "google_hotels",
            "q": q,
            "check_in_date": check_in_date,
            "check_out_date": check_out_date,
            "currency": "USD",
        })
        
        # Convert SerpResults to JSON-compatible dict
        if hasattr(results, 'model_dump'):
            results = results.model_dump(mode='json')
        else:
            # Fallback: convert to dict and then to JSON to ensure serialization
            results = json.loads(json.dumps(results, default=str))
        
        # Extract properties if available
        if isinstance(results, dict) and "properties" in results:
            return {"properties": results["properties"]}
        return results
        
    except ValueError as ve:
        error_msg = f"Invalid input parameters: {str(ve)}"
        print(f"Error in hotel_search: {error_msg}")
        return {"error": error_msg}
    except serpapi.exceptions.HTTPError as he:
        error_msg = f"SerpAPI HTTP Error: {str(he)}. Check your destination name"
        print(f"Error in hotel_search: {error_msg}")
        return {"error": error_msg}
    except Exception as e:
        error_msg = f"Unexpected error searching hotels: {str(e)}"
        print(f"Error in hotel_search: {error_msg}")
        return {"error": error_msg}
