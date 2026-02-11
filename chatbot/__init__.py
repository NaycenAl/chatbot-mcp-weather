"""
Package du chatbot
"""
from .bot import MCPChatbot

__all__ = ["MCPChatbot"]

def __init__(self):
    """Initialise le chatbot avec OpenRouter"""
    self.client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=os.getenv("OPENROUTER_API_KEY"),
        default_headers={
            "HTTP-Referer": os.getenv("OPENROUTER_APP_URL", "http://localhost"),
            "X-Title": os.getenv("OPENROUTER_APP_NAME", "MCP Chatbot"),
        }
    )
    
    # Modèle à utiliser (gratuit)
    self.model = "google/gemini-2.0-flash-exp:free"
    
    self.session: ClientSession = None
    self.stdio = None  # AJOUT ICI
    self.read = None   # AJOUT ICI
    self.write = None  # AJOUT ICI
    self.tools: List[Dict] = []
    self.conversation_history: List[Dict] = []