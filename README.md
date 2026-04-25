# AI Stock Assistant

Chat with an AI about Indian stock market data. Ask it anything about stock prices, market trends, or company financials - it'll fetch real data and give you insights.

## What's Inside

**The Chat Interface**
- Simple web interface where you type questions
- AI responds based on live market data
- Keeps conversation history

**The AI Brain**
- Uses OpenAI's GPT to understand questions
- Has tools to fetch stock data automatically
- Can analyze market trends and financial statements

**Market Data Tools**
- Real-time stock prices (NSE)
- Historical price data (OHLC)
- Daily market overview (NIFTY index)
- Financial statements & balance sheets
- Latest stock news

**Tech Stack**
- Backend: FastAPI (Python) + OpenAI API
- Frontend: React with TypeScript + Vite
- Data fetching: yfinance (free API)
- State management: Zustand
- LangChain agent for intelligent tool use

## Setup & Run

### Backend (Python)

```bash
# Create virtual environment
cd backend
python -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install fastapi uvicorn yfinance langchain openai pydantic

# Set your OpenAI API key
# Create .env file and add:
OPENAI_API_KEY=your_key_here

# Run the server
python main.py
# Backend will run at http://localhost:8000
```

### Frontend (React)

```bash
# Install & run
cd frontend
npm install
npm run dev
# Frontend will open at http://localhost:3002
```

Both need to be running - frontend talks to backend via API.

## Project Structure

```
backend/
  └── main.py          # FastAPI app + all endpoints + LangChain setup

frontend/
  └── src/
      ├── components/ChatInterface.tsx    # Chat UI
      ├── store/chatStore.ts              # Chat state (Zustand)
      └── ...other UI components
```

## Environment Setup

Create `.env` in `backend/` folder:
```
OPENAI_API_KEY=your_openai_key_here
```

That's it. The backend keeps stock data in memory, no database needed for basic use.

## How It Works

### Backend Tools (Available to AI)

```
1. get_market_overview()
   Returns: NIFTY index price & change

2. get_top_stocks()
   Returns: ~100 major Indian stocks with prices

3. get_stock_price(ticker)
   Takes: Stock ticker (e.g., "RELIANCE.NS")
   Returns: Current price

4. get_historical_stock_price(ticker, start_date, end_date)
   Takes: Ticker + date range
   Returns: OHLC data (Open, High, Low, Close)

5. get_balance_sheet(ticker)
   Returns: Company financials

6. get_stock_news(ticker)
   Returns: Latest news about the stock
```

### Frontend API

Frontend calls backend's `/api/chat` endpoint with your message. Backend:
1. Analyzes your question using OpenAI
2. Decides which tools to use
3. Fetches live data from yfinance
4. Streams response back as text

## Testing It Out

### Example Questions

Try asking in the chat:
- "What's the NIFTY index at?"
- "Give me current price of TCS"
- "How has Reliance stock moved in the last 3 months?"
- "What's the latest news about INFY?"
- "Compare the balance sheets of HDFC and ICICI"

The AI will use the tools to fetch real data and answer.

