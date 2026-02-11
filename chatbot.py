"""
Chatbot Météo - Version avec instructions strictes
"""
from dotenv import load_dotenv
import os
import json
import httpx
import urllib3
from pathlib import Path
from openai import OpenAI
from mcp_server.tools.weather import WeatherTool

load_dotenv()

# Configuration
CERT_PATH = Path(__file__).parent / "caadmin.netskope.com.crt"

# if CERT_PATH.exists():
http_client = httpx.Client(verify=str(CERT_PATH), timeout=30.0)
# else:
#     http_client = httpx.Client(verify=False, timeout=30.0)

client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("GROQ_API_KEY"),
    http_client=http_client
)

weather_tool = WeatherTool()

SYSTEM_MESSAGE = """Tu es un assistant météo. Tu DOIS TOUJOURS utiliser l'outil get_weather pour répondre.

RÈGLES ABSOLUES :
1. Si l'utilisateur mentionne une ville, appelle IMMÉDIATEMENT get_weather
2. Ne fournis JAMAIS d'informations touristiques ou générales sur une ville
3. Réponds UNIQUEMENT avec les données météo de l'outil
4. Si tu ne peux pas identifier la ville, demande clarification

Exemples :
- Utilisateur: "londres" → Appelle get_weather avec city="Londres"
- Utilisateur: "météo paris" → Appelle get_weather avec city="Paris"
- Utilisateur: "bonjour" → Réponds: "Bonjour ! Quelle ville souhaitez-vous ?"
"""

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "OUTIL OBLIGATOIRE pour toute question météo. Récupère la météo actuelle d'une ville.",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "Nom de la ville en français"
                    },
                    "lang": {
                        "type": "string",
                        "enum": ["fr"],
                        "default": "fr"
                    }
                },
                "required": ["city"],
                "additionalProperties": False
            }
        }
    }
]


def process_query(user_message):
    """Traite une question avec instruction système"""
    
    messages = [
        {"role": "system", "content": SYSTEM_MESSAGE},
        {"role": "user", "content": user_message}
    ]
    
    for iteration in range(5):
        try:
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=messages,
                tools=tools,
                tool_choice="auto",
                max_tokens=500,
                temperature=0.1  
            )
            
            message = response.choices[0].message
            
            # Si le modèle veut utiliser l'outil
            if message.tool_calls:
                
                assistant_msg = {
                    "role": "assistant",
                    "content": message.content or ""
                }
                
                if message.tool_calls:
                    assistant_msg["tool_calls"] = message.tool_calls
                
                messages.append(assistant_msg)
                
                for tool_call in message.tool_calls:
                    tool_name = tool_call.function.name
                    tool_args = json.loads(tool_call.function.arguments)
                    
                    print(f"Appel : {tool_name}({tool_args.get('city', '?')})")
                    
                    if tool_name == "get_weather":
                        city = tool_args.get("city", "Paris")
                        lang = tool_args.get("lang", "fr")
                        
                        result = weather_tool.get_weather(city, lang)
                        result_text = weather_tool.format_weather_response(result)
                    else:
                        result_text = "Outil inconnu"
                    
                    messages.append({
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "name": tool_name,
                        "content": result_text
                    })
                
            else:
                response_text = message.content or ""
                
                if len(response_text) > 200:
                    return "⚠️ Désolé, je ne peux donner que des informations météo. Reformulez votre question avec le nom d'une ville."
                
                return response_text
                
        except Exception as e:
            return f"Erreur : {e}"
    
    return "Impossible de générer une réponse"


def main():
    """Boucle principale"""
    print("=" * 60)
    print("🤖  CHATBOT MÉTÉO")
    print("=" * 60)
    print()
    print("💬 Demandez la météo d'une ville")
    print("💡 Exemple : 'Paris', 'Londres', 'Tunis'")
    print("💡 Tapez 'quit' pour quitter")
    print("=" * 60)
    print()
    
    while True:
        try:
            user_input = input("\nVous: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n👋 Au revoir !\n")
            break
        
        if user_input.lower() in ["quit", "exit", "bye"]:
            print("\n👋 Au revoir !\n")
            break
        
        if not user_input:
            continue
        
        response = process_query(user_input)
        print(f"\n🤖 MeteoBot:\n{response}\n")
        print("-" * 60)


if __name__ == "__main__":
    main()