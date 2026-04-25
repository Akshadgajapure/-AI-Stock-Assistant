from dotenv import load_dotenv
from pydantic import BaseModel

import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse

from langchain.agents import create_agent
from langchain.tools import tool
from langchain.messages import SystemMessage, HumanMessage
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import InMemorySaver

import yfinance as yf

load_dotenv()

app = FastAPI()

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

model = ChatOpenAI(
    model = 'c1/openai/gpt-5/v-20250930',
    api_key="sk-th-S9Nqqrvc3wxou0GOk9cWq6xWNCni1sWJPIdiESfnolSA6RlIFjtupoiLmh0ZMqDtyI3XxtmxSn0ISSD11Uk86I4E5r7SWL1o9wRe",
    base_url = 'https://api.thesys.dev/v1/embed/'
)

checkpointer = InMemorySaver()

@tool("get_market_overview")
def get_market_overview():
    """Get current market overview including NIFTY index price and change."""
    print("TOOL CALLED: MARKET OVERVIEW")
    nifty = yf.Ticker("^NSEI")
    data = nifty.history(period="1d")

    return {
        "nifty": float(data['Close'].iloc[-1]),
        "change": float(data['Close'].iloc[-1] - data['Open'].iloc[-1])
    }


@tool("get_top_stocks")
def get_top_stocks():
    """Get current prices of all major Indian stocks from NSE."""
    print("TOOL CALLED: TOP STOCKS")
    # Comprehensive list of major Indian stocks (NSE - National Stock Exchange)
    stocks = [
        # Financial Services
        "RELIANCE.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS", "ICICIBANK.NS",
        "WIPRO.NS", "BAJAJFINSV.NS", "LT.NS", "MARUTI.NS", "SBIN.NS",
        "BHARTIARTL.NS", "HINDUNILVR.NS", "NESTLEIND.NS", "ASIANPAINT.NS",
        "KOTAKBANK.NS", "HSTECH.NS", "DRREDDY.NS", "SUNPHARMA.NS",
        "TITAN.NS", "ULTRACEMCO.NS", "POWERGRID.NS", "JSWSTEEL.NS",
        "TATASTEEL.NS", "ADANIPORTS.NS", "ADANIGREEN.NS", "ADANIPOWER.NS",
        "APOLLOHOSP.NS", "AXISBANK.NS", "BOSCHLTD.NS", "COLPAL.NS",
        "DIVISLAB.NS", "GAIL.NS", "GICRE.NS", "HCLTECH.NS",
        "HEROMOTOCO.NS", "IBREALEST.NS", "INDIGO.NS", "IOC.NS",
        "JSWENERGY.NS", "KPITTECH.NS", "L&TFH.NS", "LTIM.NS",
        "M&M.NS", "M&MFIN.NS", "MOTHERSON.NS", "MPHASIS.NS",
        "MRF.NS", "NHPC.NS", "NTPC.NS", "ONGC.NS",
        "PAGEIND.NS", "PIIND.NS", "PPLPHARMA.NS", "RBLBANK.NS",
        "RECLTD.NS", "SHREECEM.NS", "SIEMENS.NS", "SRICEM.NS",
        "SYNGENE.NS", "TECHM.NS", "TORNTPHARM.NS", "TORRENTPHARMA.NS",
        "TVSMOTOR.NS", "UNIONBANK.NS", "UNITDSPR.NS", "VGUARD.NS",
        "VITEK.NS", "VLSRTECH.NS", "VOLTAS.NS", "WHIRLPOOL.NS",
        "WIPRO.NS", "YESBANK.NS", "ZEEL.NS", "3MINDIA.NS",
        "ABCAPITAL.NS", "ABFRL.NS", "AEGISLOG.NS", "AGRITECH.NS",
        "AJANTPHARM.NS", "AKUMS.NS", "ALANKIT.NS", "ALKEM.NS",
        "AMBER.NS", "AMBUJACEM.NS", "AMRUTANJAN.NS", "ANURAS.NS",
        "APARINDSUS.NS", "APTECHT.NS", "ARMANFRGRN.NS", "ARSHIYA.NS",
        "ARTEMISMED.NS", "ARYAMAN.NS", "ASAHISLJND.NS", "ASCENT.NS"
    ]

    result = {}
    for s in stocks:
        try:
            price = yf.Ticker(s).history(period='1d')['Close'].iloc[-1]
            result[s] = float(price)
        except:
            pass

    return result

@tool('get_stock_price', description='A function that returns the current stock price based on a ticker symbol.')
def get_stock_price(ticker: str):
    print('get_stock_price tool is being used')
    stock = yf.Ticker(ticker)
    return stock.history()['Close'].iloc[-1]


@tool('get_historical_stock_price', description='A function that returns the current stock price over time based on a ticker symbol and a start and end date.')
def get_historical_stock_price(ticker: str, start_date: str, end_date: str):
    print('get_historical_stock_price tool is being used')
    stock = yf.Ticker(ticker)
    return stock.history(start=start_date, end=end_date).to_dict()


@tool('get_balance_sheet', description='A function that returns the balance sheet based on a ticker symbol.')
def get_balance_sheet(ticker: str):
    print('get_balance_sheet tool is being used')
    stock = yf.Ticker(ticker)
    return stock.balance_sheet


@tool('get_stock_news', description='A function that returns news based on a ticker symbol.')
def get_stock_news(ticker: str):
    print('get_stock_news tool is being used')
    stock = yf.Ticker(ticker)
    return stock.news


agent = create_agent(
    model=model,
    checkpointer=checkpointer,
    tools=[
        get_stock_price,
        get_historical_stock_price,
        get_balance_sheet,
        get_stock_news,
        get_market_overview,
        get_top_stocks
    ]
)

class PromptObject(BaseModel):
    content: str
    id: str
    role: str


class RequestObject(BaseModel):
    prompt: PromptObject
    threadId: str
    responseId: str


@app.post('/api/chat')
async def chat(request: RequestObject):
    config = {'configurable': {'thread_id': request.threadId}}

    def generate():
        for token, _ in agent.stream(
            {'messages': [
                SystemMessage(
                    """You are a professional stock market assistant.

You have access to these tools:
- get_stock_price: Get current price for ANY stock ticker (e.g., RELIANCE.NS, TCS.NS, etc.)
- get_historical_stock_price: Get historical data for any stock
- get_market_overview: Get market index info
- get_top_stocks: Get ~100 major Indian stocks from NSE
- get_balance_sheet: Get financial statements
- get_stock_news: Get latest news

IMPORTANT: Users can ask about ANY stock from the Indian market by its ticker symbol (use .NS for NSE listed stocks).
You are not limited to the top_stocks list - use get_stock_price() for any specific stock ticker users mention.

Provide accurate market analysis and financial information based on real data from these tools.
Never provide predictions. Always use tools for real data.
"""
                ),
                HumanMessage(request.prompt.content),
            ]},
            stream_mode='messages',
            config=config
        ):
            if hasattr(token, 'content') and token.content:
                yield token.content

    return StreamingResponse(generate(), media_type='text/event-stream',
                             headers={
                                 'Cache-Control': 'no-cache, no-transform',
                                 'Connection': 'keep-alive',
                             })


if __name__ == '__main__':
    uvicorn.run(app, host='0.0.0.0', port=8000)