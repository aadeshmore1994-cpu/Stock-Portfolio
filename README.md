# 📊 AI Stock Dashboard

An interactive stock market dashboard built with Streamlit for tracking Indian stocks (NSE) with real-time data, watchlist management, and portfolio analysis.

## Features

- 🔍 **Stock Search** - Search for Indian stocks by symbol
- 📈 **Live Charts** - Candlestick charts with 6-month history
- ⭐ **Watchlist** - Add/remove stocks to track favorites
- 💼 **Portfolio** - Track your holdings with P&L calculations
- 🌐 **Google Finance Integration** - Embedded Google Finance view

## Requirements

- Python 3.8+
- Dependencies listed in `requirements.txt`

## Installation

1. Clone the repository:
```bash
git clone https://github.com/aadeshmore1994-cpu/Stock-Portfolio.git
cd Stock-Portfolio
```

2. Create a virtual environment (optional but recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the application with:
```bash
streamlit run app.py
```

The app will open in your default browser at `http://localhost:8501`

## How to Use

1. **Search** - Enter a stock symbol (e.g., RELIANCE, TCS, INFY) to view its price and chart
2. **Watchlist** - Add stocks to monitor in the sidebar
3. **Portfolio** - Input your holdings in CSV format (SYMBOL,QTY,BUY_PRICE) to track P&L

## Stock Symbols

Common NSE stock symbols:
- RELIANCE - Reliance Industries
- TCS - Tata Consultancy Services
- INFY - Infosys
- WIPRO - Wipro Limited
- HDFC - HDFC Bank

## License

MIT License

## Contributing

Feel free to submit issues and enhancement requests!
