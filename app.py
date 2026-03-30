# ==============================================================================

# PROJECT: SmartStock AI (CS50 Final Project)
# NOTE: This code was developed with the assistance of AI tools
# (Google Gemini) forsyntax debugging, and implementing the scikit-learn library.
# ===============================================================================

from cs50 import SQL
from flask import Flask, render_template, request, redirect
import yfinance as yf
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from datetime import timedelta

app = Flask(__name__)

db = SQL("sqlite:///project.db")

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        symbol = request.form.get("symbol").upper()

        stock = yf.Ticker(symbol)
        df = stock.history(period="6mo")

        if df.empty:
            watchlist = db.execute("SELECT symbol FROM watchlist")

            return render_template("index.html", error="Stock data not found! Please check the symbol (e.g., AAPL, TSLA).", watchlist=watchlist)

        df = df.reset_index()
        df['DayIndex'] = np.arange(len(df))

        X = df[['DayIndex']]
        y = df['Close']

        model = LinearRegression()
        model.fit(X, y)

        last_day_index = df['DayIndex'].max()
        last_date = df['Date'].max()

        future_days = pd.DataFrame({'DayIndex': [last_day_index + i for i in range(1, 8)]})
        predictions = model.predict(future_days)

        forecast_data = []
        for i, price in enumerate(predictions, 1):
            future_date = last_date + timedelta(days=i)
            forecast_data.append({
                "date": future_date.strftime('%Y-%m-%d'),
                "price": round(price, 2)
            })

        current_price = round(df['Close'].iloc[-1], 2)

        hist_df = df.tail(30)
        hist_dates = hist_df['Date'].dt.strftime('%Y-%m-%d').tolist()
        hist_prices = hist_df['Close'].round(2).tolist()

        pred_dates = [day["date"] for day in forecast_data]
        pred_prices = [day["price"] for day in forecast_data]

        return render_template("index.html",
                               symbol=symbol,
                               current_price=current_price,
                               forecast=forecast_data,
                               hist_dates=hist_dates,
                               hist_prices=hist_prices,
                               pred_dates=pred_dates,
                               pred_prices=pred_prices)

    else:
        watchlist = db.execute("SELECT symbol FROM watchlist")
        return render_template("index.html", watchlist=watchlist)

@app.route("/add", methods=["POST"])
def add():
    symbol = request.form.get("symbol")
    if symbol:
        try:
            db.execute("INSERT INTO watchlist (symbol) VALUES (?)", symbol)
        except ValueError:
            pass
    return redirect("/")

@app.route("/remove", methods=["POST"])
def remove():
    symbol = request.form.get("symbol")
    if symbol:
        db.execute("DELETE FROM watchlist WHERE symbol = ?", symbol)
    return redirect("/")
