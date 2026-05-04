# 🚨 Incident Command Simulator - Multi-Agent AI System

A professional incident response simulation system with multi-provider AI support, featuring specialized agents for DevOps, Backend, and Security analysis.

## 🎯 Features

- **LangChain ReAct Agents**: Implements LangChain's create_react_agent framework for intelligent tool use
- **Multi-Agent Architecture**: DevOps, Backend, and Security agents analyze incidents independently
- **AI-Powered Analysis**: Uses Google Gemini AI Studio as the primary provider, with OpenAI as a fallback.
- **Intelligent Tool Execution**: Agents automatically choose and execute relevant tools for analysis
- **CTO Executive Summary**: AI-generated comprehensive incident assessment and recommendations
- **Web-Based Dashboard**: Professional Streamlit interface for real-time monitoring
- **Real-time Status**: Live updates as each agent analyzes the incident
- **Report Management**: Save and retrieve incident reports from history
- **Configurable Incidents**: Choose random or specific incident types
- **State Persistence**: All incidents and analysis saved with timestamps in JSON format

## 📋 Prerequisites

- Python 3.8+
- Google Gemini API Key for primary AI access
- Optional OpenAI API Key for fallback support

## 🚀 Installation

1. **Clone/Navigate to the project directory**
   ```bash
   cd "Incident Command Simulator"
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   - Copy `.env.example` to `.env` in the project root
   - Add your Gemini AI Studio key and optionally an OpenAI key:
     ```
     GEMINI_API_KEY=your_gemini_key_here
     OPENAI_API_KEY=your_openai_key_here
     ```

## 💻 Running the Application

### Option 1: Web Dashboard (Recommended)
```bash
streamlit run app.py
```
This opens a professional web interface at `http://localhost:8501`

### Option 2: Terminal Mode
```bash
python main.py
```
Runs the simulation and saves reports to `logs/`

## 📊 How It Works

### Incident Flow
1. **Incident Generation**: System selects or loads an incident scenario
2. **Agent Analysis**: Three specialized agents analyze from their domain perspective:
   - 🔧 **DevOps Agent**: Infrastructure, networking, system health
   - ⚙️ **Backend Agent**: Application logic, database, service dependencies
   - 🔐 **Security Agent**: Security threats, vulnerabilities, access controls
3. **CTO Synthesis**: Executive summarizes findings and provides action plan
4. **Report Generation**: Complete analysis saved with timestamp

### Available Incidents
- Network Outage
- Ransomware Attack
- Email Phishing
- Disk Failure
- Printer Malfunction
- Software Bug

## 🎨 Web Interface Features

### Dashboard Sections
- **Configuration Sidebar**: Select incident type or run random simulation
- **Simulation Control**: One-click simulation execution
- **Live Status**: Real-time progress updates
- **Incident Details**: Type, severity, description, symptoms
- **Agent Reports**: Expandable cards for each agent's analysis
- **CTO Summary**: Executive-level recommendations
- **Report History**: Browse and download previous incidents

### Quick Actions
- ▶️ **Run Simulation**: Execute incident response
- 📥 **Save Report**: Store current results with timestamp
- 🔄 **Run Another**: Queue new simulation
- 📂 **View History**: Access previous incident reports
- ⬇️ **Download**: Export reports as text files

## 📂 Project Structure

```
Incident Command Simulator/
├── app.py                 # Streamlit web interface
├── main.py               # CLI entry point
├── manager.py            # Orchestration engine
├── agents.py             # AI agent definitions
├── events.py             # Incident scenarios
├── tools.py              # Available tools for agents
├── utils.py              # Helper functions
├── requirements.txt      # Python dependencies
├── .env                  # API keys (not tracked)
└── logs/                 # Saved incident reports
```

## 🔧 Configuration

### Customizing Incidents
Edit `events.py` to add new incident types:
```python
{
    "type": "Your Incident Type",
    "severity": "high",  # low, medium, high
    "description": "Detailed incident description",
    "symptoms": ["Symptom 1", "Symptom 2", "Symptom 3"]
}
```

### Modifying Agent Behavior
Edit `agents.py` to customize agent prompts and tools.

## 📊 Report Format

Generated reports include:
- Incident metadata (type, severity, timestamp)
- Full incident description and symptoms
- Individual agent RCA reports
- CTO executive summary with recommendations

## 🐛 Troubleshooting

### "GEMINI_API_KEY not found"
- Check that `.env` file exists in the project root
- Verify the Gemini AI Studio API key is correct and active
- If you also have an OpenAI key, it will be used as a fallback

### Streamlit not found
```bash
pip install streamlit
```

### Port 8501 already in use
```bash
streamlit run app.py --server.port 8502
```

## 🎓 Educational Use

This project demonstrates:
- Multi-agent AI system architecture
- LLM prompt engineering
- Real-time streaming UI with Streamlit
- Error handling and fallback mechanisms
- State management in web applications

## 📈 Future Enhancements

- [ ] Database storage for reports
- [ ] Advanced filtering and search
- [ ] Comparison between incidents
- [ ] Custom incident creation in web UI
- [ ] Agent performance metrics
- [ ] Multi-language support

## 📄 License

Created for educational purposes.

## 🤝 Support

For issues or questions, check:
1. `.env` configuration
2. API key validity
3. Python version compatibility
4. Internet connection (required for live API access)

---

**Status**: ✅ Production Ready | **Last Updated**: 2026 | **Version**: 1.0
