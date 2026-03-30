# SmartStock AI
#### Video Demo:  https://youtu.be/NpmcUecsqpo
#### Description:

Welcome to **SmartStock AI**, my final project for Harvard's CS50x.

SmartStock AI is a web-based financial application designed to help users analyze historical stock data and predict short-term future trends using Machine Learning. The primary goal of this project is to bridge the gap between data science and accessible web interfaces, allowing anyone to easily visualize stock trajectories without needing a background in data analytics. By simply entering a stock ticker symbol, the application fetches real-time data, calculates predictions, and presents an interactive chart.

### Core Features
1. **Real-time Data Fetching:** Utilizes the `yfinance` library to pull up-to-date, 6-month historical stock data directly from Yahoo Finance.
2. **Machine Learning Predictions:** Employs a Linear Regression model from the `scikit-learn` library to analyze the past 6 months of data and forecast the closing prices for the next 7 days.
3. **Interactive Visualizations:** Uses `Chart.js` to render a dynamic, responsive line chart comparing historical data (solid line) with the AI's future predictions (dashed line).
4. **Personalized Watchlist:** Features an SQLite database integration that allows users to save their favorite stocks to a watchlist for quick access and re-analysis directly from the home page.

### Project Files and Structure
To achieve these functionalities, the project is structured into several key files, each serving a specific purpose:

* **`app.py`:** This is the main backend engine of the application, written in Python using the Flask framework. It handles all the routing (`/`, `/add`, `/remove`). When a user submits a stock symbol, this file processes the `POST` request, calls the `yfinance` API, and uses `pandas` and `numpy` to clean and format the data. It then trains the Linear Regression model, generates the 7-day forecast, and passes the necessary data arrays (dates and prices) to the frontend. It also handles the SQL queries to insert, delete, and select items from the watchlist database.
* **`project.db`:** The SQLite database file. It contains a single table named `watchlist` with a `symbol` column (TEXT, UNIQUE) to store the stock tickers the user wants to keep track of.
* **`templates/index.html`:** The frontend user interface. It is written in HTML and styled using the Bootstrap 5 framework to ensure it is fully responsive on mobile and desktop devices. It uses Jinja syntax (`{% ... %}`) to dynamically render error messages, the watchlist, the current stock price, and the forecast table based on the variables passed from `app.py`. Furthermore, it contains the embedded JavaScript necessary to initialize and render the `Chart.js` canvas.

### Design Choices and Trade-offs
During the development of SmartStock AI, several technical decisions were made to balance performance, complexity, and user experience:

1.  **Why Linear Regression?** While there are more advanced Machine Learning models for time-series forecasting (like LSTM neural networks or ARIMA), I chose Linear Regression for its simplicity, speed, and reliability in identifying baseline upward or downward trends over a moderate timeframe (6 months). It is lightweight enough to run instantly on the Flask server without requiring heavy computational resources or long loading times for the user.
2.  **Why Chart.js over Matplotlib?** Initially, I considered generating static graph images using Matplotlib in Python and passing the image to the HTML. However, I opted for `Chart.js` (client-side rendering) because it provides a much more interactive experience. Users can hover over data points to see exact dates and prices, which adds a professional and modern feel to the application.
3.  **Why SQLite?** Since this project is a lightweight demonstration, using a full-scale database like PostgreSQL would be overkill. The built-in `cs50` SQL library and a simple SQLite file (`project.db`) were the perfect combination for persistent, zero-configuration local storage for the watchlist feature.

### Academic Honesty & AI Citation
*In accordance with the CS50 Final Project guidelines regarding the use of AI tools:* This project was conceptualized and developed with the assistance of Google Gemini. AI was utilized as an amplifying tool to help structure the logical flow of the data science implementation (`scikit-learn` and `pandas`), debug syntax errors, and refine the HTML/Bootstrap layout and Chart.js integration.

I have learned an incredible amount about web development, data structures, and machine learning through this journey. This was CS50!
