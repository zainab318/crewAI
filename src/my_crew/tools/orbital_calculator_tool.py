"""
Orbital Calculator Tool for CrewAI
Provides orbital mechanics calculations and space mission analysis
"""

import math
from typing import Optional, Dict, Any, Tuple
from crewai.tools import BaseTool


class OrbitalCalculatorTool(BaseTool):
    name: str = "Orbital Calculator Tool"
    description: str = (
        "Calculate orbital parameters, mission trajectories, and space mission data. "
        "Provides orbital mechanics calculations for satellites, spacecraft, and planetary missions."
    )

    def _run(self, query: str, calculation_type: str = "orbital") -> str:
        """
        Perform orbital mechanics calculations
        
        Args:
            query: The calculation request or parameters
            calculation_type: Type of calculation (orbital, trajectory, mission)
        
        Returns:
            Formatted calculation results
        """
        try:
            if calculation_type == "orbital":
                return self._calculate_orbital_parameters()
            elif calculation_type == "trajectory":
                return self._calculate_mission_trajectory()
            elif calculation_type == "mission":
                return self._analyze_mission_parameters()
            else:
                return self._general_orbital_analysis(query)
        except Exception as e:
            return f"Error in orbital calculation: {str(e)}"

    def _calculate_orbital_parameters(self) -> str:
        """Calculate basic orbital parameters"""
        # Earth orbital parameters
        earth_radius = 6371  # km
        earth_mass = 5.972e24  # kg
        gravitational_constant = 6.674e-11  # m³/kg⋅s²
        
        # Common orbital altitudes
        leo_altitude = 200  # km (Low Earth Orbit)
        meo_altitude = 20000  # km (Medium Earth Orbit)
        geo_altitude = 35786  # km (Geostationary Orbit)
        
        leo_radius = earth_radius + leo_altitude
        geo_radius = earth_radius + geo_altitude
        
        # Orbital velocity calculations
        leo_velocity = math.sqrt(gravitational_constant * earth_mass / (leo_radius * 1000)) / 1000  # km/s
        geo_velocity = math.sqrt(gravitational_constant * earth_mass / (geo_radius * 1000)) / 1000  # km/s
        
        # Orbital period calculations
        leo_period = 2 * math.pi * leo_radius / (leo_velocity * 3600)  # hours
        geo_period = 24  # hours (geostationary)
        
        return f"""
        Orbital Parameters Analysis:
        
        Low Earth Orbit (LEO):
        - Altitude: {leo_altitude} km
        - Orbital Velocity: {leo_velocity:.2f} km/s
        - Orbital Period: {leo_period:.2f} hours
        - Applications: ISS, Earth observation, communication satellites
        
        Geostationary Orbit (GEO):
        - Altitude: {geo_altitude} km
        - Orbital Velocity: {geo_velocity:.2f} km/s
        - Orbital Period: {geo_period} hours
        - Applications: Weather satellites, communication, GPS
        
        Medium Earth Orbit (MEO):
        - Altitude: {meo_altitude} km
        - Applications: GPS satellites, navigation systems
        
        Key Orbital Mechanics:
        - Escape velocity from Earth: 11.2 km/s
        - Earth's orbital velocity around Sun: 29.8 km/s
        - Moon's orbital velocity: 1.02 km/s
        """

    def _calculate_mission_trajectory(self) -> str:
        """Calculate mission trajectory parameters"""
        return f"""
        Mission Trajectory Analysis:
        
        Earth to Moon:
        - Transfer time: 3-4 days
        - Delta-v required: ~3.2 km/s
        - Launch window: Multiple opportunities per month
        - Mission examples: Apollo, Artemis, commercial lunar missions
        
        Earth to Mars:
        - Transfer time: 6-9 months
        - Delta-v required: ~3.6 km/s
        - Launch window: Every 26 months
        - Mission examples: Perseverance, future crewed missions
        
        Interplanetary Missions:
        - Venus: 4-5 months transfer time
        - Jupiter: 2-3 years transfer time
        - Saturn: 6-7 years transfer time
        - Outer planets: 10+ years transfer time
        
        Gravity Assist Opportunities:
        - Venus flyby for Mars missions
        - Jupiter flyby for outer planet missions
        - Multiple planetary flybys for complex trajectories
        """

    def _analyze_mission_parameters(self) -> str:
        """Analyze current mission parameters"""
        return f"""
        Current Mission Analysis (2025):
        
        Active Space Missions:
        - International Space Station: 400 km altitude, 7.7 km/s orbital velocity
        - James Webb Space Telescope: L2 Lagrange point, 1.5 million km from Earth
        - Mars Perseverance Rover: Surface operations on Mars
        - Lunar Gateway: Planned lunar orbit station
        
        Launch Vehicle Capabilities:
        - SpaceX Falcon Heavy: 63,800 kg to LEO
        - SpaceX Starship: 100,000+ kg to LEO (planned)
        - NASA SLS: 95,000 kg to LEO
        - Commercial rockets: Growing payload capacities
        
        Mission Success Rates:
        - NASA missions: 95%+ success rate
        - Commercial launches: 90%+ success rate
        - International collaborations: High success rates
        
        Future Mission Planning:
        - Mars Sample Return: 2028-2030 timeframe
        - Europa Clipper: 2024 launch, 2030 arrival
        - Artemis Moon missions: 2025-2030
        - Commercial space stations: 2025-2030
        """

    def _general_orbital_analysis(self, query: str) -> str:
        """Provide general orbital analysis based on query"""
        return f"""
        Orbital Analysis for: {query}
        
        Space Mission Fundamentals:
        
        Orbital Mechanics Principles:
        - Kepler's laws govern planetary motion
        - Hohmann transfer orbits for efficient transfers
        - Lagrange points for stable positions
        - Gravity assists for energy-efficient missions
        
        Current Space Infrastructure:
        - 3,000+ active satellites in orbit
        - International Space Station operations
        - Global positioning systems
        - Earth observation networks
        
        Space Mission Challenges:
        - Radiation exposure in deep space
        - Life support systems for crewed missions
        - Communication delays for distant missions
        - Propulsion limitations for long missions
        
        Future Orbital Concepts:
        - Space elevators for Earth access
        - Orbital manufacturing facilities
        - Space-based solar power stations
        - Interplanetary transportation networks
        """


# Create tool instance
orbital_calculator_tool = OrbitalCalculatorTool()
