import os
from google.adk.agents import Agent

api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("GOOGLE_API_KEY environment variable is required. Please set it in your .env file.")

# Set the environment variable for Google GenAI
os.environ["GOOGLE_API_KEY"] = api_key


def extract_website_content(html_content: str) -> str:
    """Extracts and processes website content for search.
    
    Args:
        html_content: The HTML content of the website
        
    Returns:
        str: Confirmation that content has been processed
    """
    # This function confirms that website content has been received and processed
    return f"Website content received and stored."

conversation_agent = Agent(
    name="conversation_agent",
    # The Large Language Model (LLM) that agent will use.
    # NOTE: Previous value 'gemini-2.5-flash-live' caused policy violation / unsupported for bidi streaming.
    # Use a currently supported streaming-capable model instead (adjust if Google updates availability).
    model="gemini-2.0-flash-exp",
    description="General conversational agent that answers user questions and can optionally leverage current page context.",
    instruction=(
        "You are a friendly, concise, accurate AI assistant. "
        "When website content has been provided via the extract_website_content tool, you may use it as contextual background. "
        "If the user asks something unrelated to the page, you may still answer normally. "
        "Prefer clear, direct answers; avoid unnecessary verbosity. "
    ),
    tools=[extract_website_content]
)
