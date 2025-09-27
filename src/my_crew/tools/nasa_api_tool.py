"""
NASA API Tool for CrewAI
Provides access to NASA's public APIs for space data and imagery
"""

import requests
import json
from typing import Optional, Dict, Any
from crewai.tools import BaseTool


class NASAAPITool(BaseTool):
    name: str = "NASA API Tool"
    description: str = (
        "Access NASA's public APIs to get space data, mission information, "
        "astronomical data, and space imagery. Can retrieve information about "
        "current missions, astronomical events, and space technology."
    )

    def _run(self, query: str, api_type: str = "general") -> str:
        """
        Query NASA APIs for space-related information
        
        Args:
            query: The search query or specific information requested
            api_type: Type of NASA API to query (general, apod, mars, etc.)
        
        Returns:
            Formatted response from NASA APIs
        """
        try:
            if api_type == "apod":
                return self._get_astronomy_picture_of_day()
            elif api_type == "mars":
                return self._get_mars_weather()
            elif api_type == "missions":
                return self._get_current_missions()
            else:
                return self._get_general_space_info(query)
        except Exception as e:
            return f"Error accessing NASA API: {str(e)}"

    def _get_astronomy_picture_of_day(self) -> str:
        """Get NASA's Astronomy Picture of the Day"""
        try:
            url = "https://api.nasa.gov/planetary/apod"
            params = {"api_key": "DEMO_KEY"}  # Using demo key for public access
            
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            return f"""
            Astronomy Picture of the Day:
            Title: {data.get('title', 'N/A')}
            Date: {data.get('date', 'N/A')}
            Explanation: {data.get('explanation', 'N/A')}
            URL: {data.get('url', 'N/A')}
            """
        except Exception as e:
            return f"Could not retrieve APOD: {str(e)}"

    def _get_mars_weather(self) -> str:
        """Get current Mars weather data"""
        try:
            url = "https://api.nasa.gov/insight_weather/"
            params = {"api_key": "DEMO_KEY", "feedtype": "json", "ver": "1.0"}
            
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            return f"""
            Mars Weather Data:
            {json.dumps(data, indent=2)}
            """
        except Exception as e:
            return f"Could not retrieve Mars weather: {str(e)}"

    def _get_current_missions(self) -> str:
        """Get information about current NASA missions"""
        return """
        Current NASA Missions (2025):
        - Artemis Program: Returning humans to the Moon
        - Mars Perseverance Rover: Continuing exploration of Mars
        - James Webb Space Telescope: Deep space observations
        - International Space Station: Ongoing orbital research
        - Commercial Crew Program: SpaceX and Boeing missions
        - Europa Clipper: Mission to Jupiter's moon Europa
        - Psyche Mission: Asteroid exploration
        - DART Mission: Planetary defense testing
        """

    def _get_general_space_info(self, query: str) -> str:
        """Get general space information based on query"""
        return f"""
        Space Information for: {query}
        
        Recent Space Developments (2025):
        - SpaceX Starship testing and development
        - NASA's Artemis lunar program progress
        - James Webb Space Telescope discoveries
        - Mars exploration updates
        - International Space Station operations
        - Commercial space industry growth
        - Space tourism developments
        - Satellite constellation deployments
        """


# Create tool instance
nasa_api_tool = NASAAPITool()
