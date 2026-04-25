# AI Stock Assistant - Professional Edition

A production-ready AI-powered stock analysis assistant built with Next.js, FastAPI, and LangChain.

## Features

✨ **Professional UI**
- Modern Next.js + Tailwind CSS + Shadcn/ui components
- Real-time chat interface with message history
- Dark mode support
- Responsive design

🤖 **AI Capabilities**
- Advanced stock analysis using OpenAI via Thesys
- Multi-tool support for market data
- Context-aware responses
- Conversation history persistence

📊 **Stock Tools**
- Real-time market overview (NIFTY)
- Top stocks tracking
- Historical price data
- Balance sheet analysis
- Stock news integration

🔐 **Security & Architecture**
- JWT authentication
- PostgreSQL database
- Environment-based configuration
- CORS support
- Production-ready error handling

## Tech Stack

### Frontend
- **Framework**: Next.js 15
- **UI Components**: Shadcn/ui
- **Styling**: Tailwind CSS
- **State Management**: Zustand
- **Data Fetching**: Axios
- **Charts**: Recharts
- **Icons**: Lucide React

### Backend
- **Framework**: FastAPI
- **LLM**: ChatOpenAI (Thesys)
- **Agent Framework**: LangChain + LangGraph
- **Database**: PostgreSQL + SQLAlchemy
- **Authentication**: JWT + Passlib
- **Market Data**: yfinance

### DevOps
- **Containerization**: Docker + Docker Compose
- **CI/CD**: GitHub Actions
- **Frontend Deployment**: Vercel
- **Backend Deployment**: Railway

## Quick Start

### Prerequisites
- Node.js 20+
- Python 3.11+
- PostgreSQL 15+
- Docker & Docker Compose (optional)

### Local Development

#### 1. Setup Backend

```bash
cd backend

# Copy environment template
cp .env.example .env

# Install dependencies
uv pip install -e .

# Create .env with your Thesys credentials
# (API key is already included, just ensure DATABASE_URL is set)

# Start database
docker run -d -e POSTGRES_PASSWORD=postgres -p 5432:5432 postgres:15

# Run migrations (if using Alembic)
alembic upgrade head

# Start server
uv run main.py
```

Backend runs at `http://localhost:8888`

#### 2. Setup Frontend

```bash
cd frontend

# Install dependencies
npm install

# Create .env.local
echo "NEXT_PUBLIC_API_URL=http://localhost:8888" > .env.local

# Start dev server
npm run dev
```

Frontend runs at `http://localhost:3000`

### Docker Setup (Recommended)

```bash
# Copy environment files
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env.local

# Start all services
docker-compose up -d

# Access
# Frontend: http://localhost:3000
# Backend: http://localhost:8888
# Database: localhost:5432
```

## Project Structure

```
AI Stock Assistant/
├── backend/
│   ├── main.py              # FastAPI app & chat endpoint
│   ├── config.py            # Configuration & settings
│   ├── database.py          # Database setup
│   ├── models.py            # SQLAlchemy models (User, ChatSession, etc.)
│   ├── auth.py              # Authentication utilities
│   ├── tools.py             # LangChain tools (stock functions)
│   └── pyproject.toml       # Python dependencies
│
├── frontend/
│   ├── src/
│   │   ├── app/             # Next.js app directory
│   │   │   ├── layout.tsx   # Root layout
│   │   │   └── page.tsx     # Main chat page
│   │   ├── components/
│   │   │   ├── ChatInterface.tsx  # Chat UI component
│   │   │   └── ui/          # Shadcn/ui components
│   │   ├── store/
│   │   │   └── chatStore.ts # Zustand chat store
│   │   └── lib/
│   │       └── utils.ts     # Utilities
│   └── package.json
│
├── .github/
│   └── workflows/           # CI/CD pipelines
│       ├── backend.yml
│       └── frontend.yml
│
├── docker-compose.yml       # Local development setup
└── README.md
```

## Environment Variables

### Backend (.env)
```env
# LLM (Thesys)
THESYS_API_KEY=sk-...
THESYS_BASE_URL=https://api.thesys.dev/v1/embed/

# Database
DATABASE_URL=postgresql://user:pass@localhost:5432/stock_assistant

# Security
SECRET_KEY=your-secret-key
```

### Frontend (.env.local)
```env
NEXT_PUBLIC_API_URL=http://localhost:8888
```

## API Endpoints

### Chat
```
POST /api/chat
Content-Type: application/json

{
  "prompt": {
    "content": "What is the NIFTY index at?",
    "id": "msg-1",
    "role": "user"
  },
  "threadId": "session-1",
  "responseId": "resp-1"
}

Response: Server-Sent Events (streaming)
```

## Database Schema

### Users Table
- `id` (UUID, PK)
- `email` (String, Unique)
- `username` (String, Unique)
- `hashed_password` (String)
- `created_at` (DateTime)
- `updated_at` (DateTime)

### Chat Sessions
- `id` (UUID, PK)
- `user_id` (FK)
- `title` (String)
- `created_at` (DateTime)
- `updated_at` (DateTime)

### Chat Messages
- `id` (UUID, PK)
- `session_id` (FK)
- `role` (String) - "user" or "assistant"
- `content` (Text)
- `created_at` (DateTime)

### Watchlist Items
- `id` (UUID, PK)
- `user_id` (FK)
- `ticker` (String)
- `added_at` (DateTime)

### Stock Alerts
- `id` (UUID, PK)
- `user_id` (FK)
- `ticker` (String)
- `alert_type` (String)
- `threshold` (Integer)
- `is_active` (Boolean)

## Available Tools

The assistant has access to these market data tools:

1. **get_market_overview()** - Get NIFTY index price and change
2. **get_top_stocks()** - Get prices for top Indian stocks
3. **get_stock_price(ticker)** - Get current stock price
4. **get_historical_stock_price(ticker, start_date, end_date)** - Historical data
5. **get_balance_sheet(ticker)** - Balance sheet data
6. **get_stock_news(ticker)** - Latest news for a stock

## Development Workflow

### Adding New Features

1. **Backend Route**
   - Add endpoint in `main.py`
   - Add database model in `models.py` if needed
   - Test with curl or Postman

2. **Frontend Component**
   - Create component in `src/components/`
   - Use Shadcn/ui for consistent styling
   - Update `src/store/chatStore.ts` if state needed

3. **Testing**
   ```bash
   # Backend
   cd backend
   pytest --v

   # Frontend
   cd frontend
   npm run test
   ```

## Deployment

### Frontend (Vercel)
```bash
cd frontend
vercel deploy --prod
```

### Backend (Railway)
1. Push code to GitHub
2. Connect GitHub to Railway
3. Set environment variables
4. Deploy

Or use the CI/CD pipeline:
- Set `RAILWAY_TOKEN` and `RAILWAY_SERVICE_ID` in GitHub Secrets
- Push to `main` branch - automatic deployment

### Docker Deployment
```bash
# Build images
docker build -t stock-assistant-backend ./backend
docker build -t stock-assistant-frontend ./frontend

# Run
docker run -p 8888:8888 stock-assistant-backend
docker run -p 3000:3000 stock-assistant-frontend
```

## Future Enhancements

- 📈 Real-time stock charts with TradingView
- 🔔 Price alert notifications
- 💼 Portfolio tracking
- 🤖 Vector database (Pinecone) for semantic search
- 📊 Advanced analytics dashboard
- 🔄 caching with Redis
- 📱 Mobile app

## Security Notes

⚠️ **Important:**
- Never commit `.env` files
- Use strong `SECRET_KEY` in production
- Enable HTTPS in production
- Use environment variables for all sensitive data
- Implement rate limiting for production
- Validate all user inputs

## Troubleshooting

### Database Connection Error
```bash
# Check PostgreSQL is running
docker ps | grep postgres

# Check DATABASE_URL in .env
echo $DATABASE_URL
```

### Frontend API Errors
```bash
# Check backend is running
curl http://localhost:8888/docs

# Check CORS configuration
# Verify CORS_ORIGINS in backend config.py
```

### Missing Dependencies
```bash
# Backend
cd backend && uv pip install -e .

# Frontend
cd frontend && npm install
```

## Contributing

1. Create feature branch: `git checkout -b feature/amazing-feature`
2. Commit changes: `git commit -m 'Add amazing feature'`
3. Push to branch: `git push origin feature/amazing-feature`
4. Open Pull Request

## License

MIT

## Support

For issues and questions:
- GitHub Issues
- Email: support@example.com

---

Built with ❤️ for professional stock analysis
