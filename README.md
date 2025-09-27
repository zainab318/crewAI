# 🚀 Space Exploration & Astronomy Research Crew

An advanced CrewAI-powered multi-agent system for comprehensive space exploration and astronomy research. This crew combines specialized AI agents with custom tools to analyze space missions, astronomical discoveries, and space technology developments.

## 🌟 Features

### 🤖 Specialized AI Agents

- **Space Data Analyst**: Analyzes space mission data, satellite observations, and space technology developments
- **Mission Specialist**: Researches current and upcoming space missions, launch schedules, and mission objectives  
- **Astrophysics Researcher**: Investigates astronomical discoveries, exoplanet research, and theoretical astrophysics
- **Space Reporting Analyst**: Creates comprehensive reports on space exploration developments and astronomical findings

### 🛠️ Custom Tools

- **NASA API Tool**: Access to NASA's public APIs for space data, mission information, and space imagery
- **Space News Tool**: Latest space news, mission updates, and astronomical discoveries
- **Orbital Calculator Tool**: Orbital mechanics calculations, mission trajectories, and space mission analysis

### 🎯 Research Capabilities

- Current space missions and launch schedules
- Astronomical discoveries and exoplanet findings
- Space technology developments and breakthroughs
- Orbital mechanics and mission planning
- Space agency activities (NASA, ESA, SpaceX, etc.)
- International space station operations
- Commercial space industry developments

## 🚀 Quick Start

### Prerequisites

- Python 3.10+ (tested with Python 3.13)
- Gemini API key from [Google AI Studio](https://ai.dev/apikey)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/zainab318/CrewAI-.git
   cd CrewAI-
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv venv
   # On Windows
   .\venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -e .
   ```

4. **Set up environment variables**
   ```bash
   # Create .env file
   echo "GEMINI_API_KEY=your_gemini_api_key_here" > .env
   echo "GEMINI_MODEL=gemini/gemini-2.0-flash-001" >> .env
   echo "CREWAI_VERBOSE=true" >> .env
   ```

### Running the Crew

```bash
# Run the space exploration research crew
python src/my_crew/main.py
```

## 📁 Project Structure

```
my_crew/
├── .env                           # Environment variables
├── pyproject.toml                 # Project dependencies
├── README.md                      # This file
├── src/my_crew/
│   ├── __init__.py
│   ├── main.py                    # Entry point
│   ├── crew.py                    # Crew configuration
│   ├── config/
│   │   ├── agents.yaml            # Agent definitions
│   │   └── tasks.yaml             # Task definitions
│   └── tools/                     # Custom tools
│       ├── __init__.py
│       ├── nasa_api_tool.py       # NASA API integration
│       ├── space_news_tool.py     # Space news aggregation
│       └── orbital_calculator_tool.py  # Orbital mechanics
└── tests/                         # Test files
```

## 🔧 Configuration

### Agents Configuration

The crew includes four specialized agents defined in `config/agents.yaml`:

- **Space Data Analyst**: Focuses on mission data and technology developments
- **Mission Specialist**: Tracks current and upcoming space missions
- **Astrophysics Researcher**: Investigates astronomical discoveries
- **Space Reporting Analyst**: Synthesizes findings into comprehensive reports

### Tasks Configuration

Four main tasks defined in `config/tasks.yaml`:

1. **Space Data Analysis**: Analyze mission data and technology developments
2. **Mission Research**: Research current and upcoming space missions
3. **Astrophysics Discovery**: Investigate astronomical discoveries
4. **Comprehensive Reporting**: Synthesize all findings into detailed reports

### Custom Tools

Each tool provides specialized functionality:

- **NASA API Tool**: Real-time access to NASA's public APIs
- **Space News Tool**: Latest space news and developments
- **Orbital Calculator**: Orbital mechanics and mission calculations

## 🎯 Usage Examples

### Basic Research

```python
from my_crew.main import run

# Run the crew with default space exploration topic
run()
```

### Custom Research Topics

Modify the topic in `main.py`:

```python
inputs = {
    'topic': 'Mars Exploration',
    'current_year': '2025'
}
```

### Available Topics

- Space Exploration & Astronomy (default)
- Mars Exploration
- Lunar Missions
- Exoplanet Research
- Space Technology
- Commercial Space Industry
- International Space Station
- Deep Space Missions

## 📊 Output

The crew generates comprehensive reports including:

- **Space Mission Analysis**: Current and upcoming missions
- **Astronomical Discoveries**: Latest findings and research
- **Technology Developments**: Space technology breakthroughs
- **Mission Planning**: Orbital mechanics and trajectory analysis
- **Space Agency Activities**: NASA, ESA, SpaceX, and other agencies
- **Commercial Space**: Private sector developments

## 🛠️ Development

### Adding New Agents

1. Define agent in `config/agents.yaml`
2. Add agent method in `crew.py`
3. Create corresponding task in `config/tasks.yaml`

### Creating Custom Tools

1. Create tool class inheriting from `BaseTool`
2. Implement `_run` method
3. Import and assign to agents in `crew.py`

### Example Custom Tool

```python
from crewai_tools import BaseTool

class CustomSpaceTool(BaseTool):
    name: str = "Custom Space Tool"
    description: str = "Description of your tool"
    
    def _run(self, query: str) -> str:
        # Your tool logic here
        return "Tool output"
```

## 🔧 Troubleshooting

### Common Issues

1. **API Key Error**: Ensure your Gemini API key is correctly set in `.env`
2. **Import Errors**: Make sure all dependencies are installed with `pip install -e .`
3. **Tool Errors**: Check that custom tools are properly imported in `crew.py`

### Debug Mode

Enable verbose logging:

```bash
export CREWAI_VERBOSE=true
python src/my_crew/main.py
```

## 📈 Performance

- **Processing Time**: 2-5 minutes for comprehensive research
- **Output Quality**: High-quality, detailed reports with citations
- **Scalability**: Easily extensible with additional agents and tools
- **Reliability**: Robust error handling and fallback mechanisms

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- [CrewAI](https://github.com/joaomdmoura/crewAI) for the multi-agent framework
- [Google Gemini](https://ai.google.dev/) for the LLM capabilities
- [NASA APIs](https://api.nasa.gov/) for space data access
- The space exploration community for inspiration

## 📞 Support

For questions, issues, or contributions:

- Create an issue on GitHub
- Contact the development team
- Check the documentation for common solutions

---

**🚀 Ready to explore the cosmos with AI!** 🌌