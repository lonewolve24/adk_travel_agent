# Travel Agent Demo - Multi-Agent AI System

A powerful multi-agent AI system built with Google's Agent Development Kit (ADK) that intelligently routes travel requests to specialized agents for flights, hotels, visa requirements, and complete travel planning.

## Features

- **Intelligent Routing**: Root agent understands user requests and calls the right specialized agent
- **Flight Search**: Find flights between any two cities using SerpAPI
- **Hotel Search**: Discover accommodations at your destination
- **Visa & Documentation**: Get visa requirements and travel documents needed
- **Travel Planning**: Complete travel itinerary combining all services
- **Error Handling**: Robust try-catch blocks with helpful error messages
- **Parallel Processing**: Each agent operates independently based on user needs

## Architecture

```
Root Agent (LlmAgent with routing intelligence)
├── Travel Research Agent (Visa, documents, health requirements)
├── Flight Search Agent (Find flights between airports)
├── Hotel Search Agent (Find accommodations)
└── Summary Agent (Combines all outputs into complete plan)
```

## Prerequisites

- Python 3.10+
- `uv` package manager
- Google Cloud Project with Vertex AI enabled
- SerpAPI API key
- Google AI Studio API key (optional, for free tier)

## Setup Instructions

### 1. Clone and Navigate to Project

```bash
cd /home/ai/Desktop/bwai
```

### 2. Install Dependencies

```bash
uv sync
```

This installs all dependencies from `pyproject.toml`.

### 3. Configure Environment Variables

Create/update `executive/.env`:

```
GOOGLE_GENAI_USE_VERTEXAI=1
SERPAPI_API_KEY=your_serpapi_key_here
```

**Note**: 
- Set `GOOGLE_GENAI_USE_VERTEXAI=1` to use Google Cloud credits (Vertex AI)
- Set `GOOGLE_GENAI_USE_VERTEXAI=0` to use free Google AI Studio API

### 4. Authenticate with Google Cloud

```bash
# Login to Google Cloud
gcloud auth application-default login

# Set your Google Cloud project
gcloud config set project YOUR_PROJECT_ID

# Enable Vertex AI API
gcloud services enable aiplatform.googleapis.com

# Grant yourself permission to use Vertex AI
gcloud projects add-iam-policy-binding YOUR_PROJECT_ID \
  --member="user:$(gcloud config get-value account)" \
  --role="roles/aiplatform.user"
```

### 5. Get API Keys

#### SerpAPI Key
1. Sign up at https://serpapi.com
2. Go to dashboard and copy your API key
3. Add to `executive/.env`

#### Google API Key (Optional - for free tier)
1. Go to https://ai.studio/projects
2. Create a new project
3. Copy the API key
4. Add to `executive/.env` if using free tier

## Running the Application

### Start the Web Server

```bash
uv run adk web
```

The web interface will be available at `http://localhost:8000`

### Usage Examples

**1. Search for Flights**
```
"Find me flights from Paris (CDG) to Tokyo (NRT)"
```
→ Root agent calls Flight Search Agent

**2. Get Visa Information**
```
"I'm from the US and want to travel to Japan. What documents do I need?"
```
→ Root agent calls Travel Research Agent

**3. Search for Hotels**
```
"Find hotels in Barcelona"
```
→ Root agent calls Hotel Search Agent

**4. Complete Travel Plan**
```
"I'm Sarah from UK going to Thailand. I need flights, hotels, and visa info. Budget is $5000"
```
→ Root agent calls all agents and combines results

## Project Structure

```
bwai/
├── executive/
│   ├── agent.py           # Root orchestrator agent
│   ├── subagent.py        # Specialized sub-agents (flight, hotel, research, summary)
│   ├── prompt.py          # All agent instructions/prompts
│   ├── tools.py           # SerpAPI integration functions
│   ├── .env               # Environment variables (NOT in git)
│   └── __init__.py        # Package initialization
├── pyproject.toml         # Python dependencies
├── uv.lock                # Locked dependency versions
├── README.md              # This file
└── main.py                # Entry point
```

## Key Components

### Agents

1. **Root Agent** (LlmAgent)
   - Understands user requests
   - Routes to appropriate sub-agents
   - Uses intelligent decision-making

2. **Travel Research Agent**
   - Researches visa requirements
   - Lists required documents
   - Provides health/vaccination info
   - Checks safety advisories

3. **Flight Search Agent**
   - Searches flights via SerpAPI
   - Extracts airport codes from city names
   - Compares prices and options

4. **Hotel Search Agent**
   - Searches accommodations via SerpAPI
   - Respects budget constraints
   - Provides location and amenity info

5. **Summary Agent**
   - Combines all agent outputs
   - Creates comprehensive travel plan
   - Organizes by priority and timeline

### Tools

- `flight_search(departure_id, arrival_id)` - Search flights
- `hotel_search(destination_city)` - Search hotels
- `google_search` - Web search for research (built-in ADK tool)

## Error Handling

All functions include try-catch blocks that handle:
- **ValueError**: Missing or invalid input parameters
- **HTTPError**: API request failures
- **Generic Exception**: Unexpected errors

Error messages are descriptive and help users debug issues.

## Troubleshooting

### "Permission denied" Error
```bash
gcloud projects add-iam-policy-binding PROJECT_ID \
  --member="user:$(gcloud config get-value account)" \
  --role="roles/aiplatform.user"
```

### "Invalid airport codes" Error
The AI automatically converts city names to IATA codes. If it fails, provide explicit codes:
- Paris → CDG or ORY
- Tokyo → NRT or HND
- New York → JFK or LGA

### "Destination not found" Error
Provide more specific destination information:
- ❌ "Paris"
- ✅ "Paris, France" or "Paris Hotels"

### SerpAPI Rate Limit
If hitting rate limits, wait a few minutes or upgrade your SerpAPI plan.

## Next Steps

- Add memory/database for storing travel history
- Implement user authentication
- Create booking integration with airlines/hotels
- Add multi-language support
- Build mobile app interface

## License

MIT

## Support

For issues or questions, refer to:
- [Google ADK Documentation](https://google.github.io/adk-docs/)
- [SerpAPI Documentation](https://serpapi.com/docs)
- [Vertex AI Documentation](https://cloud.google.com/vertex-ai/docs)
