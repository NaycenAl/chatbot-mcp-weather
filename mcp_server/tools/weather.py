"""
Outil météo utilisant l'API WeatherAPI
"""
import os
import requests
from typing import Dict, Any

class WeatherTool:
    """Classe pour gérer les requêtes météo"""
    
    def __init__(self):
        """Initialise l'outil avec la clé API"""
        self.api_key = os.getenv("WEATHER_API_KEY")
        self.base_url = "http://api.weatherapi.com/v1/current.json"
        
        if not self.api_key:
            raise ValueError("WEATHER_API_KEY manquante dans .env")
    
    def get_weather(self, city: str, lang: str = "fr") -> Dict[str, Any]:
        """
        Récupère la météo pour une ville donnée
        
        Args:
            city: Nom de la ville
            lang: Langue de la réponse (fr, en, ar, etc.)
        
        Returns:
            Dictionnaire avec les données météo
        """
        try:
            # Construire l'URL de requête
            params = {
                "key": self.api_key,
                "q": city,
                "lang": lang,
                "aqi": "no"  
            }
            
            # Faire la requête HTTP
            response = requests.get(self.base_url, params=params, timeout=10)
            response.raise_for_status() 
            
            # Parser la réponse JSON
            data = response.json()
            
            weather_info = {
                "ville": data["location"]["name"],
                "pays": data["location"]["country"],
                "temperature": data["current"]["temp_c"],
                "ressenti": data["current"]["feelslike_c"],
                "condition": data["current"]["condition"]["text"],
                "humidite": data["current"]["humidity"],
                "vent_kmh": data["current"]["wind_kph"],
                "derniere_maj": data["current"]["last_updated"]
            }
            
            return {
                "success": True,
                "data": weather_info
            }
            
        except requests.exceptions.RequestException as e:
            return {
                "success": False,
                "error": f"Erreur de connexion à l'API : {str(e)}"
            }
        
        except KeyError as e:
            # Données manquantes dans la réponse
            return {
                "success": False,
                "error": f"Ville introuvable ou données incomplètes : {str(e)}"
            }
        
        except Exception as e:
            # Autre erreur
            return {
                "success": False,
                "error": f"Erreur inattendue : {str(e)}"
            }
    
    def format_weather_response(self, weather_data: Dict[str, Any]) -> str:
        """
        Formate les données météo en texte lisible
        
        Args:
            weather_data: Données retournées par get_weather()
        
        Returns:
            Texte formaté
        """
        if not weather_data["success"]:
            return f"{weather_data['error']}"
        
        data = weather_data["data"]
        
        response = f"""🌍 Météo à {data['ville']}, {data['pays']}

🌡️ Température : {data['temperature']}°C (ressenti {data['ressenti']}°C)
☁️ Conditions : {data['condition']}
💧 Humidité : {data['humidite']}%
💨 Vent : {data['vent_kmh']} km/h
"""
        
        return response