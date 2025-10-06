# 📧 Cold Email Agent System

> AI-powered multi-agent system for generating and sending personalized cold sales emails

[![Python](https://img.shields.io/badge/python-3.12+-blue.svg)](https://www.python.org/downloads/)
[![OpenAI Agents SDK](https://img.shields.io/badge/OpenAI-Agents%20SDK-green.svg)](https://openai.github.io/openai-agents-python/)
[![UV](https://img.shields.io/badge/uv-package%20manager-purple.svg)](https://docs.astral.sh/uv/)
[![SendGrid](https://img.shields.io/badge/SendGrid-Email%20API-blue.svg)](https://sendgrid.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
---

## 🎯 Overview

This project implements an intelligent cold email automation system using the **OpenAI Agents SDK**. Three specialized AI agents generate different email styles (Professional, Friendly, Creative), and a Planner Agent evaluates them, picks the best one, and automatically sends it to prospects via SendGrid.

### Key Features

- 🤖 **Multi-Agent System** - Three writer agents with distinct personalities
- 🎯 **Smart Selection** - Planner agent evaluates and picks the best email
- ⚡ **Parallel Execution** - All agents run concurrently using `asyncio.gather`
- 📧 **Automated Sending** - Direct integration with SendGrid API
- 📊 **Email Tracking** - SQLite database logs all sent emails
- 🔐 **Secure** - API keys managed via `.env` file
- 🧪 **Testable** - Comprehensive test suite included

---

## 🏗️ Architecture

```
┌─────────────┐
│   CSV File  │
│  (Leads)    │
└──────┬──────┘
       │
       ▼
┌─────────────────────────────────────┐
│      Planner Agent                  │
│  (Orchestrates everything)          │
└─────────────┬───────────────────────┘
              │
      ┌───────┴────────┐
      │                │
      ▼                ▼
┌──────────┐    ┌──────────────┐
│ Generate │    │  Evaluate &  │
│ 3 Emails │───▶│  Pick Best   │
│ (Parallel)│    └──────┬───────┘
└──────────┘           │
  • Pro                ▼
  • Friendly    ┌─────────────┐
  • Creative    │ Send Email  │
                │   (Tool)    │
                └─────┬───────┘
                      │
                      ▼
              ┌──────────────┐
              │   SendGrid   │
              │   + SQLite   │
              └──────────────┘
```

---

## 📂 Project Structure

```
email_automation/
├── src/
│   ├── __init__.py
│   ├── main.py              # Main entry point
│   ├── agent.py             # Multi-agent system (3 writers + picker)
│   ├── init_db.py           # Database initialization
│   └── utils/
│       ├── __init__.py
│       └── email_utils.py   # Email sending tool & tracking
├── data/
│   ├── leads.csv            # Input leads (name, email, company)
│   └── sent_emails.db       # SQLite tracking (auto-created)
├── tests/
│   └── test_agent.py        # Unit tests
├── .env                     # API keys (DO NOT COMMIT)
├── .gitignore
├── pyproject.toml           # UV package config
├── uv.lock                  # Dependency lock file
└── README.md
```

---

## 🚀 Quick Start

### Prerequisites

- Python 3.12 or higher
- [UV package manager](https://docs.astral.sh/uv/)
- OpenAI API key
- SendGrid API key (free tier available)

### Installation

1. **Clone the repository**

```bash
git clone https://github.com/Husnain-AI-coder/Email_Automation.git
cd email_automation
```

2. **Install dependencies with UV**

```bash
uv sync
```

3. **Set up environment variables**

Create a `.env` file in the project root:

```env
# OpenAI API Key
OPENAI_API_KEY=sk-proj-your-key-here

# SendGrid API Key
SENDGRID_API_KEY=SG.your-key-here

# Optional: Agent Configuration
AGENT_MODEL=gpt-4o-mini
AGENT_TEMPERATURE=0.7
```

4. **Prepare your leads**

Create `data/leads.csv` with your prospects:

```csv
name,email,company
John Smith,john@techcorp.com,TechCorp Inc
Jane Doe,jane@startup.io,StartupXYZ
```

5. **Initialize database** (optional - auto-created on first run)

```bash
uv run python -m src.init_db
```

---

## 💻 Usage

### Run the Complete Workflow

```bash
uv run python -m src.main
```

**What happens:**
1. Reads prospects from `data/leads.csv`
2. For each prospect:
   - Generates 3 different email styles in parallel
   - Evaluates all 3 emails
   - Picks the best one
   - Sends it via SendGrid
   - Logs to database
3. Displays results and statistics

### Example Output

```
🚀 Starting Cold Email Campaign
============================================================
📋 Found 2 prospects in CSV

============================================================
[1/2] Processing: John Smith
Email: john@techcorp.com
Company: TechCorp Inc
============================================================

🤖 Generating emails from all three agents...
📝 Professional Agent writing...
📝 Friendly Consultant writing...
📝 Creative Storyteller writing...
✅ All emails generated!

======================================================================
📧 EMAIL 1 - PROFESSIONAL
======================================================================
Hi John,

I noticed TechCorp Inc is growing rapidly in the enterprise space...
[email content]

======================================================================
📧 EMAIL 2 - FRIENDLY
======================================================================
Hey John,

Hope you're having a great day! I've been following TechCorp's journey...
[email content]

======================================================================
📧 EMAIL 3 - CREATIVE
======================================================================
John,

Remember the last time you had to manually process 1000 leads?
[email content]

======================================================================
🏆 EVALUATION RESULTS
======================================================================
Winner: CREATIVE
Scores: Pro=78, Friendly=82, Creative=91

Reasoning: The creative email uses a strong pattern-interrupt...

======================================================================
✅ Email sent to john@techcorp.com (Status: 202)
======================================================================

⏳ Waiting 5 seconds before next prospect...
```

---

## 🧪 Testing

Run the test suite:

```bash
uv run pytest -v tests/
```

Test individual components:

```bash
# Test agent system only
uv run python -m src.agent

# Test email sending tool
uv run python -m src.utils.email_utils
```

---

## 🛠️ Configuration

### Agent Personalities

You can customize agent instructions in `src/agent.py`:

```python
professional = Agent(
    name="Professional",
    instructions="Your custom instructions here..."
)
```

### Email Tracking

All sent emails are logged in `data/sent_emails.db`:

Query sent emails:

```bash
sqlite3 data/sent_emails.db "SELECT * FROM sent_emails;"
```

---

## 📊 Database Schema

```sql
-- Sent emails tracking
CREATE TABLE IF NOT EXISTS sent_emails (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    recipient_email TEXT NOT NULL,
    recipient_name TEXT,
    company TEXT,
    subject TEXT,
    body TEXT,
    sent_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status TEXT DEFAULT 'sent'
);
```

---

## 🔐 Security

- ✅ API keys stored in `.env` (never commit this file)
- ✅ `.gitignore` configured to exclude sensitive data
- ✅ Database file excluded from version control

---

## 📝 Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `OPENAI_API_KEY` | OpenAI API key for agents | ✅ Yes |
| `SENDGRID_API_KEY` | SendGrid API key for email | ✅ Yes |
| `SENDER_EMAIL` | Verified sender email | Optional |
| `SENDER_NAME` | Sender name | Optional |
| `AGENT_MODEL` | OpenAI model (default: gpt-4o-mini) | Optional |
| `AGENT_TEMPERATURE` | Temperature (default: 0.7) | Optional |

##  Troubleshooting

### SendGrid 401 Unauthorized

- Verify your API key in `.env`
- Check sender email is verified in SendGrid

### Database Locked

If you get "database is locked":

```bash
rm data/sent_emails.db
uv run python -m src.init_db
```

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 🙏 Acknowledgments

- [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/) - Agent framework
- [SendGrid](https://sendgrid.com/) - Email delivery API
- [UV](https://docs.astral.sh/uv/) - Fast Python package manager

---

## 📧 Contact

For questions or support, please open an issue on GitHub.

---

**⭐ If you find this project helpful, please give it a star!**