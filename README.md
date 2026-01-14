# Smart Emergency Alert MCP Server

A production-ready Model Context Protocol (MCP) server for emergency detection, severity classification, and automated alerting with Gmail integration and AI agent support.

## 🚀 Features

- **Event Detection**: Analyzes raw signals (smoke, gas, etc.) to identify emergency types
- **Severity Classification**: Rule-based severity (LOW to CRITICAL) and urgency determination
- **Real Email Alerts**: Gmail SMTP integration for actual emergency notifications
- **MCP Client**: Lightweight, reusable Python package for tool invocation
- **AI Agent**: LLaMA 3.1-powered reasoning agent for autonomous emergency response

## 📋 Prerequisites

- Python 3.10+
- [Ollama](https://ollama.com/) with `llama3.1` model (for AI agent)
- Gmail account with App Password

## 🔧 Installation

1. **Clone the repository**:
   ```bash
   git clone <your-repo-url>
   cd smart_emergency_mcp
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Pull LLaMA 3.1 model** (for AI agent):
   ```bash
   ollama pull llama3.1
   ```

4. **Configure environment variables**:
   ```bash
   cp .env.example app/.env
   ```
   
   Edit `app/.env` and add your Gmail credentials:
   ```
   GMAIL_ADDRESS=your-email@gmail.com
   GMAIL_APP_PASSWORD=your-app-password
   ```

   > **Note**: Get your Gmail App Password from [Google Account Settings](https://myaccount.google.com/apppasswords)

## 🎯 Quick Start

### 1. Start the MCP Server

```bash
uvicorn app.main:app --reload
```

Server will start at `http://localhost:8000`

### 2. Run the Manual Demo (Recommended)

```bash
python demo_agent_manual.py
```

**Output:**
```
=== EMERGENCY ALERT SYSTEM DEMO ===
Step 1: Detecting event...
Result: {"event_type": "FIRE", "confidence": 0.95}

Step 2: Classifying severity...
Result: {"severity": "CRITICAL", "urgency": "IMMEDIATE"}

Step 3: Sending alert...
Result: {"status": "SENT"}
```

✅ **Email sent successfully!**

### 3. Run the AI Agent (Experimental)

```bash
python run_agent.py
```

The AI agent uses **LLaMA 3.1** to autonomously:
1. Detect the emergency type
2. Classify severity
3. Send alerts if needed
4. Provide reasoning explanations

## 📁 Project Structure

```
smart_emergency_mcp/
├── app/
│   ├── main.py              # FastAPI server
│   ├── models/schemas.py    # Pydantic models
│   ├── rules/logic.py       # Deterministic rules
│   ├── services/notification.py  # Gmail SMTP
│   └── tools/               # MCP tools
│       ├── detect.py
│       ├── classify.py
│       └── alert.py
├── client/                  # MCP client package
│   ├── mcp_client.py
│   ├── models.py
│   ├── tool_registry.py
│   └── errors.py
├── agent/                   # AI agent (LLaMA 3.1)
│   ├── agent.py            # Core reasoning loop
│   ├── prompts.py          # System prompts
│   ├── context.py          # Context management
│   └── output.py           # Output formatting
├── demo.py                 # Client demo
├── demo_agent_manual.py    # Manual workflow demo
├── run_agent.py            # AI agent entry point
└── README.md
```

## 🧪 Testing

Run the test suite:
```bash
pytest tests/
```

## 🤖 AI Agent Models

The agent is configured to use **LLaMA 3.1** by default. You can modify `agent/prompts.py` to use:

- `llama3.1` (4.9GB) - **Recommended** for best results
- `llama3.2:3b` (2GB) - Lighter alternative
- `phi3` (2.2GB) - Smallest, less reliable

See `AGENT_MODEL_GUIDE.md` for detailed model recommendations.

## 🔐 Security Notes

- **Never commit `.env` files** - They contain sensitive credentials
- Use Gmail App Passwords, not your actual password
- The `.gitignore` is configured to exclude sensitive files

## 📝 API Endpoints

### Detect Event
```bash
POST /tools/detect_event
{
  "source": "Kitchen Sensor",
  "signal": "Smoke detected",
  "location": "Apt 4B"
}
```

**Response:**
```json
{
  "event_type": "FIRE",
  "confidence": 0.95
}
```

### Classify Severity
```bash
POST /tools/classify_severity
{
  "event_type": "FIRE",
  "confidence": 0.95,
  "time": "2024-10-27T18:30:00Z",
  "location_type": "Residential"
}
```

**Response:**
```json
{
  "severity": "CRITICAL",
  "urgency": "IMMEDIATE"
}
```

### Send Alert
```bash
POST /tools/send_alert
{
  "severity": "CRITICAL",
  "channels": ["EMAIL"],
  "recipients": ["user@example.com"],
  "message": "Emergency alert!"
}
```

**Response:**
```json
{
  "status": "SENT"
}
```

## 🎓 Learn More

- [MCP Documentation](https://modelcontextprotocol.io/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Ollama Documentation](https://ollama.com/)

## 📄 License

MIT License - feel free to use this project for learning and production!

## 🙏 Acknowledgments

Built with FastAPI, Pydantic, and LLaMA 3.1 via Ollama.
