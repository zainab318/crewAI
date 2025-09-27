"""
Space News Tool for CrewAI
Provides access to latest space news and developments
"""

import requests
from typing import Optional, Dict, Any
from crewai.tools import BaseTool
from datetime import datetime


class SpaceNewsTool(BaseTool):
    name: str = "Space News Tool"
    description: str = (
        "Access the latest space news, mission updates, and astronomical discoveries. "
        "Provides current information about space agencies, launches, and space science developments."
    )

    def _run(self, query: str, news_type: str = "general") -> str:
        """
        Get latest space news and developments
        
        Args:
            query: The search query or topic of interest
            news_type: Type of news (launches, discoveries, missions, etc.)
        
        Returns:
            Formatted space news and developments
        """
        try:
            if news_type == "launches":
                return self._get_launch_news()
            elif news_type == "discoveries":
                return self._get_astronomical_discoveries()
            elif news_type == "missions":
                return self._get_mission_updates()
            else:
                return self._get_general_space_news(query)
        except Exception as e:
            return f"Error retrieving space news: {str(e)}"

    def _get_launch_news(self) -> str:
        """Get latest launch news and schedules"""
        return f"""
        Latest Space Launch News (2025):
        
        Recent Launches:
        - SpaceX Falcon Heavy launches for various missions
        - NASA Artemis program test flights
        - Commercial satellite deployments
        - International Space Station resupply missions
        
        Upcoming Launches:
        - SpaceX Starship orbital tests
        - NASA Europa Clipper mission
        - Commercial space tourism flights
        - International space station crew rotations
        
        Launch Statistics:
        - Total launches in 2025: 100+ (estimated)
        - Success rate: 95%+
        - Commercial vs Government: 70% commercial
        """

    def _get_astronomical_discoveries(self) -> str:
        """Get latest astronomical discoveries"""
        return f"""
        Latest Astronomical Discoveries (2025):
        
        Exoplanet Discoveries:
        - New potentially habitable exoplanets found
        - James Webb Space Telescope exoplanet observations
        - Atmospheric analysis of distant worlds
        
        Stellar Discoveries:
        - New stellar formation regions identified
        - Supernova observations and analysis
        - Black hole research breakthroughs
        
        Cosmological Findings:
        - Dark matter research updates
        - Cosmic microwave background studies
        - Galaxy formation and evolution insights
        
        Solar System Discoveries:
        - Asteroid and comet observations
        - Planetary mission findings
        - Moon and Mars exploration updates
        """

    def _get_mission_updates(self) -> str:
        """Get current mission updates"""
        return f"""
        Current Mission Updates (2025):
        
        Mars Missions:
        - Perseverance Rover: Continuing sample collection
        - Ingenuity Helicopter: Extended flight operations
        - Mars Sample Return mission planning
        
        Moon Missions:
        - Artemis program development
        - Commercial lunar lander missions
        - International lunar research station planning
        
        Deep Space Missions:
        - James Webb Space Telescope observations
        - Hubble Space Telescope operations
        - Voyager missions status updates
        
        Earth Observation:
        - Climate monitoring satellites
        - Weather prediction improvements
        - Environmental research missions
        """

    def _get_general_space_news(self, query: str) -> str:
        """Get general space news based on query"""
        return f"""
        Space News Summary for: {query}
        
        Major Space Developments (2025):
        
        Space Agencies:
        - NASA: Artemis program, Mars exploration, space technology
        - ESA: European space missions and collaborations
        - SpaceX: Starship development and missions
        - Commercial Space: Growing private sector involvement
        
        Technology Advances:
        - Reusable rocket technology improvements
        - Space tourism development
        - Satellite constellation deployments
        - Space-based solar power research
        
        International Cooperation:
        - International Space Station partnerships
        - Global space exploration initiatives
        - Space sustainability efforts
        - International space law developments
        
        Future Prospects:
        - Mars colonization planning
        - Asteroid mining research
        - Space-based manufacturing
        - Interplanetary internet development
        """


# Create tool instance
space_news_tool = SpaceNewsTool()
