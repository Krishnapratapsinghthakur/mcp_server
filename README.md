# 🤖 MCP Crypto Price Agent

> **The best way to learn anything is to build it.**

A fully working AI Agent built from scratch using **Model Context Protocol (MCP)** and **Google Gemini** that fetches live cryptocurrency prices. No templates. No copy-paste. Every line written by hand.

---

## 🧠 What is MCP?

**Model Context Protocol** is an emerging standard that lets AI agents connect to real world tools and services. Think of it as giving your AI a pair of hands — it can reach out, grab live data, and use it to answer your questions autonomously.

---

## 🏗️ Architecture

The project is split into two parts that talk to each other:

```
┌─────────────────────────────────────────────────────┐
│                     client.py                        │
│                                                      │
│   User Question                                      │
│       │                                              │
│       ▼                                              │
│   Google Gemini (ReAct Agent)                        │
│       │                                              │
│       ▼                                              │
│   Should I call a tool?                              │
│       │                                              │
│   YES ▼                                              │
│   ToolNode ──────────────────────────────────────┐  │
│                                                   │  │
└───────────────────────────────────────────────────┼──┘
                                                    │
                    stdio transport                 │
                                                    ▼
┌───────────────────────────────────────────────────────┐
│                     server.py                          │
│                                                        │
│   get_crypto_price(coin_id)                            │
│       │                                                │
│       ▼                                                │
│   CoinGecko API ──► Live Price ──► Back to Agent       │
│                                                        │
└───────────────────────────────────────────────────────┘
```

---

## ⚙️ Tech Stack

| Technology | Role |
|---|---|
| 🔷 **LangGraph** | Builds the ReAct agent graph |
| 🔷 **Model Context Protocol (MCP)** | Connects agent to external tools |
| 🔷 **Google Gemini 2.0 Flash** | The LLM brain of the agent |
| 🔷 **FastMCP** | Spins up the MCP tool server |
| 🔷 **httpx** | Async HTTP calls to CoinGecko API |
| 🔷 **Pydantic** | State validation |
| 🔷 **Python asyncio** | Async end to end pipeline |

---

## 🔄 How the ReAct Loop Works

```
User: "What is the price of bitcoin?"
        │
        ▼
   🧠 Gemini REASONS: "I need to call get_crypto_price"
        │
        ▼
   🔧 ACTS: Calls get_crypto_price("bitcoin")
        │
        ▼
   👀 OBSERVES: "$95,000 USD"
        │
        ▼
   💬 Final Answer: "The current price of Bitcoin is $95,000 USD"
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- Google Gemini API key ([Get one here](https://aistudio.google.com/app/apikey))

### Installation

```bash
# Clone the repository
git clone https://github.com/Krishnapratapsinghthakur/mcp_server
cd mcp-crypto-agent

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install mcp httpx langchain-mcp-adapters langgraph langchain-google-genai python-dotenv
```

### Setup Environment Variables

Create a `.env` file in the root of the project:

```env
GOOGLE_API_KEY=your_actual_api_key_here
```

### Run the Agent

```bash
python client.py
```

---

## 📁 Project Structure

```
mcp-crypto-agent/
│
├── server.py        # MCP Server — crypto price tool using CoinGecko API
├── client.py        # MCP Client — ReAct AI agent powered by Gemini
├── .env             # Your API keys (never commit this!)
├── .gitignore       # Make sure .env is in here
└── README.md        # You are here
```

---

## 💡 What I Learned Building This

- `async/await` only truly clicked when I **had** to use it
- The **ReAct pattern** is beautiful in practice — the agent reasons, acts, observes, and repeats on its own
- Real errors teach more than clean tutorials — deprecation warnings, sync vs async conflicts, debugging under pressure
- Writing code from scratch is **10x more valuable** than running someone else's notebook

---

## 🔮 What's Next

- [ ] Add more tools (e.g. market cap, price history, trending coins)
- [ ] Connect multiple MCP servers together
- [ ] Add conditional reasoning paths based on user intent
- [ ] Build a simple UI on top

---

## 🤝 Contributing

Found a bug? Have an idea? Feel free to open an issue or submit a pull request. All contributions are welcome!

---

## 📄 License

MIT License — feel free to use this for your own learning!

---

<div align="center">

**If this helped you learn something new, drop a ⭐ on the repo — it means a lot!**

Built with 🔥 by krishna (https://github.com/Krishnapratapsinghthakur)

</div>
