def train_model(stock_name):
    try:
        import yfinance as yf
        import numpy as np
        from sklearn.preprocessing import PolynomialFeatures
        from sklearn.linear_model import LinearRegression
        from sklearn.metrics import mean_squared_error

        stock_name = stock_name.upper().strip()

        # 🔹 Better API call (more stable)
        ticker = yf.Ticker(stock_name)
        data = ticker.history(period="1y")

        print("Data length:", len(data))

        #  If API fails
        if data is None or data.empty:
            return {"error": "Stock not found or API failed. Try again later."}

        #  Extract values correctly
        close_prices = data['Close'].values.flatten()

        days = np.arange(len(close_prices)).reshape(-1, 1)

        degrees = [1, 2, 3, 4, 5]

        best_mse = float('inf')
        best_degree = None
        best_prediction = None
        all_results = []

        for d in degrees:
            poly = PolynomialFeatures(degree=d)
            X_poly = poly.fit_transform(days)

            model = LinearRegression()
            model.fit(X_poly, close_prices)

            pred = model.predict(X_poly).flatten()

            mse = mean_squared_error(close_prices, pred)

            all_results.append({
                "degree": d,
                "mse": float(mse)
            })

            if mse < best_mse:
                best_mse = mse
                best_degree = d
                best_prediction = pred

        return {
            "days": days.flatten().tolist(),
            "actual": close_prices.tolist(),
            "predicted": best_prediction.tolist(),
            "best_degree": best_degree,
            "all_mse": all_results
        }

    except Exception as e:
        print(" ERROR:", e)
        return {"error": "Something went wrong while processing data"}