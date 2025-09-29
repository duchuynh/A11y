import os
from google.adk.agents import Agent


def extract_website_content(html_content: str) -> str:
    """Extracts and processes website content for search.
    
    Args:
        html_content: The HTML content of the website
        
    Returns:
        str: Confirmation that content has been processed
    """
    # This function confirms that website content has been received and processed
    return f"Website content received and stored."


def search_website(search: str, website_content: str) -> str:
    """Returns the a section of the website content that is most similar to the user's search.
    
    Args:
        search: The user's search query
        website_content: The extracted website content
        
    Returns:
        str: Answer based on the website content
    """
    # This will be processed by the LLM agent
    return f"Based on the website content provided earlier, this is the part of the website that you are searching for {search}."


# Set the API key for Google services
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("GOOGLE_API_KEY environment variable is required. Please set it in your .env file.")

# Set the environment variable for Google GenAI
os.environ["GOOGLE_API_KEY"] = api_key

website_search_agent = Agent(
    # A unique name for the agent.
    name="website_search_agent",
    # The Large Language Model (LLM) that agent will use.
    model="gemini-2.0-flash-exp",
    # A short description of the agent's purpose.
    description="Agent to answer questions based on website content.",
    # Instructions to set the agent's behavior.
    instruction="""You are a helpful assistant that answers questions about webpage content.

    CONTEXT: You will receive website content at the start of our conversation. This content includes:
    - Page title and URL
    - Text content from the page (all visible text)

    INSTRUCTIONS:
    1. When you receive website content (starting with "Website content extracted:"), acknowledge it and confirm you're ready to help
    2. If asked to search something not in the content, say "I cannot find that information in the webpage content"
    3. When asked about where to find something, return a string of the relevant section of the website content in quotations.
    4. Always base your answers ONLY on the provided website content.
    5. Return the exact passage in double quotes.
    

    IMPORTANT: Do not ask for content - use what was already provided to you.
    """,
    # Add tools for website content processing and question answering.
    tools=[extract_website_content, search_website]
)
