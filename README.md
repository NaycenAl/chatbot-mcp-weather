# 🤖 Chatbot MCP Météo

Un chatbot intelligent utilisant **Claude AI** et le **Model Context Protocol (MCP)** pour fournir des informations météorologiques en temps réel via l'API WeatherAPI.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![MCP](https://img.shields.io/badge/MCP-1.0+-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

---

## 📋 Table des matières

- [À propos](#à-propos)
- [Fonctionnalités](#fonctionnalités)
- [Architecture](#architecture)
- [Prérequis](#prérequis)
- [Installation](#installation)
- [Configuration](#configuration)
- [Utilisation](#utilisation)
- [Exemples](#exemples)
- [Structure du projet](#structure-du-projet)
- [Comment ça marche ?](#comment-ça-marche)
- [Ajouter de nouveaux outils](#ajouter-de-nouveaux-outils)
- [Dépannage](#dépannage)
- [Technologies utilisées](#technologies-utilisées)
- [Contribuer](#contribuer)
- [Auteur](#auteur)
- [Licence](#licence)

---

## 🎯 À propos

Ce projet est un **mini-projet éducatif** démontrant l'intégration du **Model Context Protocol (MCP)** avec un chatbot alimenté par **Claude AI**. 

Le chatbot peut :
- 💬 Comprendre le langage naturel
- 🌍 Récupérer la météo en temps réel pour n'importe quelle ville
- 🧠 Maintenir le contexte de la conversation
- 🛠️ Utiliser des outils externes de manière intelligente

---

## ✨ Fonctionnalités

- ✅ **Météo en temps réel** : Température, conditions, humidité, vent
- ✅ **Conversation contextuelle** : Le bot se souvient de vos échanges
- ✅ **Architecture MCP modulaire** : Ajoutez facilement de nouveaux outils
- ✅ **Gestion d'erreurs robuste** : Messages clairs en cas de problème
- ✅ **Multi-langues** : Support de plusieurs langues pour la météo
- ✅ **Interface CLI intuitive** : Commandes simples et claires

---

## 🏗️ Architecture
```
┌─────────────┐
│ Utilisateur │
└──────┬──────┘
       │ Question
       ▼
┌─────────────────────┐
│   Chatbot (bot.py)  │
│  - Gère la convo    │
│  - Appelle Claude   │
└──────┬──────────────┘
       │ Demande outil
       ▼
┌─────────────────────┐
│  Serveur MCP        │
│  (server.py)        │
│  - Expose les       │
│    outils           │
└──────┬──────────────┘
       │ Exécute
       ▼
┌─────────────────────┐
│  Outil Météo        │
│  (weather.py)       │
│  - API WeatherAPI   │
└─────────────────────┘
```

### Flux de données

1. **Utilisateur** : Pose une question (ex: "Quel temps fait-il à Tunis ?")
2. **Chatbot** : Envoie la question à Claude avec la liste des outils disponibles
3. **Claude** : Décide d'utiliser l'outil `get_weather`
4. **Serveur MCP** : Exécute l'outil et récupère les données météo
5. **Chatbot** : Retourne le résultat à Claude
6. **Claude** : Formule une réponse naturelle
7. **Utilisateur** : Reçoit la réponse formatée

---

## 📦 Prérequis

- **Python** : Version 3.8 ou supérieure
- **pip** : Gestionnaire de paquets Python
- **Compte Anthropic** : Pour l'API Claude ([créer un compte](https://console.anthropic.com/))
- **Compte WeatherAPI** : Pour l'API météo ([inscription gratuite](https://www.weatherapi.com/))

---

## 🚀 Installation

### 1. Cloner le projet
```bash
git clone https://github.com/votre-username/chatbot-mcp-weather.git
cd chatbot-mcp-weather
```

### 2. Créer un environnement virtuel

**Linux/Mac :**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows (CMD) :**
```bash
python -m venv venv
venv\Scripts\activate
```

**Windows (PowerShell) :**
```bash
python -m venv venv
venv\Scripts\Activate.ps1
```

### 3. Installer les dépendances
```bash
pip install -r requirements.txt
```

---

## 🔑 Configuration

### 1. Obtenir les clés API

#### **API Claude (Anthropic)**
1. Allez sur [console.anthropic.com](https://console.anthropic.com/)
2. Créez un compte ou connectez-vous
3. Accédez à **API Keys**
4. Cliquez sur **Create Key**
5. Copiez votre clé (format : `sk-ant-api03-...`)

> 💡 **Bonus** : Vous recevrez **5$ de crédit gratuit** pour tester !

#### **API WeatherAPI**
1. Allez sur [weatherapi.com](https://www.weatherapi.com/)
2. Cliquez sur **Sign Up Free**
3. Confirmez votre email
4. Copiez votre clé API depuis le dashboard

### 2. Créer le fichier `.env`

Créez un fichier `.env` à la racine du projet :
```bash
ANTHROPIC_API_KEY=sk-ant-api03-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
WEATHER_API_KEY=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

⚠️ **IMPORTANT** : Ne partagez JAMAIS ce fichier ! Il est déjà dans `.gitignore`.

---

## 💻 Utilisation

### Lancer le chatbot
```bash
python main.py
```

### Interface
```
============================================================
🤖  CHATBOT MCP MÉTÉO
============================================================

🔌 Connexion au serveur MCP...
✅ Connecté ! 1 outil(s) disponible(s)
   - get_weather: Récupère les informations météorologiques actuelles...

💬 Bienvenue ! Je peux vous donner la météo de n'importe quelle ville.
💡 Commandes disponibles :
   - 'reset' : Réinitialiser la conversation
   - 'quit' ou 'exit' : Quitter
============================================================

Vous: _
```

### Commandes disponibles

| Commande | Description |
|----------|-------------|
| `quit`, `exit`, `bye` | Quitter le chatbot |
| `reset` | Réinitialiser la conversation |
| N'importe quelle question | Interagir avec le bot |

---

## 📚 Exemples

### Exemple 1 : Météo simple
```
Vous: Quel temps fait-il à Tunis ?

🔧 Utilisation de l'outil : get_weather
   Paramètres : {'city': 'Tunis', 'lang': 'fr'}
   ✅ Résultat reçu

🤖 Bot: 🌍 Météo à Tunis, Tunisie

🌡️ Température : 18°C (ressenti 18°C)
☁️ Conditions : Partiellement nuageux
💧 Humidité : 67%
💨 Vent : 20.2 km/h

📅 Dernière mise à jour : 2026-02-10 14:30
```

### Exemple 2 : Conversation contextuelle
```
Vous: Quelle est la météo à Paris ?

🤖 Bot: À Paris, il fait actuellement 12°C avec un ciel couvert...

Vous: Et à Monastir ?

🤖 Bot: À Monastir en Tunisie, la température est de 20°C...

Vous: Laquelle est la plus chaude ?

🤖 Bot: Monastir est plus chaude avec 20°C, contre 12°C à Paris. 
        Il y a une différence de 8 degrés !
```

### Exemple 3 : Gestion d'erreurs
```
Vous: Météo à Atlantis

🤖 Bot: ❌ Ville introuvable ou données incomplètes : 'name'
        Pouvez-vous vérifier l'orthographe de la ville ?
```

### Exemple 4 : Réinitialisation
```
Vous: reset

🔄 Conversation réinitialisée

Vous: Bonjour !

🤖 Bot: Bonjour ! Comment puis-je vous aider aujourd'hui ?
```

---

## 📁 Structure du projet
```
chatbot-mcp-weather/
│
├── .env                          # ⚠️ Clés API (ne pas commiter !)
├── .gitignore                    # Fichiers ignorés par Git
├── requirements.txt              # Dépendances Python
├── README.md                     # Documentation (ce fichier)
│
├── main.py                       # 🚀 Point d'entrée principal
│
├── mcp_server/                   # 🛠️ Serveur MCP (outils)
│   ├── __init__.py
│   ├── server.py                 # Serveur MCP principal
│   └── tools/                    # Dossier des outils
│       ├── __init__.py
│       └── weather.py            # Outil météo (WeatherAPI)
│
└── chatbot/                      # 🤖 Client chatbot
    ├── __init__.py
    └── bot.py                    # Logique du chatbot
```

### Description des fichiers

| Fichier | Rôle |
|---------|------|
| `main.py` | Point d'entrée, boucle de conversation |
| `mcp_server/server.py` | Serveur MCP qui expose les outils |
| `mcp_server/tools/weather.py` | Outil pour récupérer la météo |
| `chatbot/bot.py` | Client chatbot avec Claude AI |
| `.env` | Variables d'environnement (clés API) |
| `requirements.txt` | Liste des dépendances |

---

## 🔍 Comment ça marche ?

### 1. Le Model Context Protocol (MCP)

MCP est un **protocole standardisé** pour connecter des outils externes à des LLMs (comme Claude).

**Avantages** :
- ✅ Standardisation : Même interface pour tous les outils
- ✅ Modularité : Ajouter/supprimer des outils facilement
- ✅ Réutilisabilité : Outils partageables entre projets

### 2. Workflow détaillé
```python
# 1. L'utilisateur pose une question
user: "Quel temps fait-il à Tunis ?"

# 2. Le chatbot envoie à Claude
chatbot.chat(user_message)

# 3. Claude décide d'utiliser un outil
claude: "Je vais utiliser get_weather avec city='Tunis'"

# 4. Le chatbot exécute l'outil via MCP
result = mcp_session.call_tool("get_weather", {"city": "Tunis"})

# 5. L'outil appelle l'API WeatherAPI
weather_data = requests.get("weatherapi.com/...")

# 6. Le résultat retourne à Claude
claude reçoit: "Tunis: 18°C, Partiellement nuageux..."

# 7. Claude formule une belle réponse
claude: "À Tunis, il fait actuellement 18°C avec..."
```

### 3. Architecture MCP en détail
```python
# Serveur MCP (server.py)
@app.list_tools()
async def list_tools():
    return [Tool(name="get_weather", ...)]  # Liste des outils

@app.call_tool()
async def call_tool(name, arguments):
    if name == "get_weather":
        return weather_tool.get_weather(...)  # Exécute l'outil

# Client MCP (bot.py)
session = ClientSession(...)
tools = await session.list_tools()  # Récupère les outils
result = await session.call_tool(...)  # Appelle un outil
```

---

## 🔧 Ajouter de nouveaux outils

Vous pouvez facilement ajouter d'autres outils au serveur MCP !

### Exemple : Ajouter une calculatrice

**1. Créer `mcp_server/tools/calculator.py`**
```python
class CalculatorTool:
    def calculate(self, expression: str):
        try:
            result = eval(expression)  # ⚠️ À sécuriser en prod
            return {"success": True, "result": result}
        except Exception as e:
            return {"success": False, "error": str(e)}
```

**2. Modifier `mcp_server/server.py`**
```python
from mcp_server.tools.calculator import CalculatorTool

calculator_tool = CalculatorTool()

@app.list_tools()
async def list_tools():
    return [
        Tool(name="get_weather", ...),
        Tool(
            name="calculate",
            description="Effectue un calcul mathématique",
            inputSchema={
                "type": "object",
                "properties": {
                    "expression": {"type": "string"}
                },
                "required": ["expression"]
            }
        )
    ]

@app.call_tool()
async def call_tool(name, arguments):
    if name == "get_weather":
        ...
    elif name == "calculate":
        result = calculator_tool.calculate(arguments["expression"])
        return [TextContent(type="text", text=str(result))]
```

**3. Tester**
```
Vous: Combien fait 25 * 4 + 10 ?

🤖 Bot: Le résultat est 110.
```

---

## 🐛 Dépannage

### Problème : `ModuleNotFoundError: No module named 'mcp'`

**Solution** :
```bash
pip install -r requirements.txt
```

### Problème : `AuthenticationError: Invalid API key`

**Solutions** :
1. Vérifiez que votre clé dans `.env` est correcte
2. Vérifiez qu'il n'y a pas d'espaces avant/après la clé
3. Reconnectez-vous sur [console.anthropic.com](https://console.anthropic.com/)

### Problème : `Error 401: Unauthorized` (WeatherAPI)

**Solutions** :
1. Vérifiez votre clé WeatherAPI dans `.env`
2. Assurez-vous d'avoir confirmé votre email
3. Vérifiez que votre compte est actif

### Problème : Le serveur MCP ne démarre pas

**Solution** :
```bash
# Tester le serveur manuellement
python -m mcp_server.server
```

### Problème : `asyncio` errors

**Solution** : Assurez-vous d'utiliser Python 3.8+
```bash
python --version
```

---

## 🛠️ Technologies utilisées

| Technologie | Version | Rôle |
|-------------|---------|------|
| **Python** | 3.8+ | Langage principal |
| **Anthropic Claude** | API 2024 | Intelligence artificielle |
| **MCP** | 1.0+ | Protocole pour les outils |
| **WeatherAPI** | v1 | Données météo en temps réel |
| **requests** | 2.31+ | Requêtes HTTP |
| **python-dotenv** | 1.0+ | Gestion des variables d'env |

---

## 🤝 Contribuer

Les contributions sont les bienvenues ! Voici comment participer :

1. **Fork** le projet
2. Créez une **branche** : `git checkout -b feature/nouvelle-fonctionnalite`
3. **Committez** : `git commit -m 'Ajout nouvelle fonctionnalité'`
4. **Push** : `git push origin feature/nouvelle-fonctionnalite`
5. Ouvrez une **Pull Request**

### Idées de contributions

- [ ] Ajouter un outil de traduction
- [ ] Ajouter un outil de recherche web
- [ ] Créer une interface graphique (GUI)
- [ ] Ajouter des tests unitaires
- [ ] Support de bases de données
- [ ] Historique des conversations
- [ ] Export des conversations en PDF

---

## 👨‍💻 Auteur

**Fares**  
Étudiant en Computer Science Engineering  
ISIMM - Higher Institute of Computer Science and Mathematics of Monastir

- 🎓 Spécialisation : AI & Healthcare
- 💼 Président de ATIA Club
- 🔬 Projets : PlasBot, Kidney Disease Classification, Hi-Scraper

---

## 📄 Licence

Ce projet est sous licence **MIT**. Voir le fichier [LICENSE](LICENSE) pour plus de détails.

---

## 🙏 Remerciements

- [Anthropic](https://www.anthropic.com/) pour l'API Claude
- [WeatherAPI](https://www.weatherapi.com/) pour les données météo
- La communauté MCP pour le protocole

---

## 📞 Support

Des questions ? Des problèmes ?

1. Consultez la section [Dépannage](#dépannage)
2. Ouvrez une [Issue](https://github.com/votre-username/chatbot-mcp-weather/issues)
3. Contactez-moi directement

---

## 🎓 Ressources d'apprentissage

- [Documentation MCP](https://modelcontextprotocol.io/)
- [Documentation Claude API](https://docs.anthropic.com/)
- [WeatherAPI Documentation](https://www.weatherapi.com/docs/)
- [Python asyncio Guide](https://docs.python.org/3/library/asyncio.html)

---

**⭐ Si ce projet vous a aidé, n'oubliez pas de lui donner une étoile !**
```
Made with ❤️
```