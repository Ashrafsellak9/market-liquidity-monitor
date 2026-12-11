# import pandas library
import pandas as pd 

# creation cotations dataframe
cotations = pd.DataFrame({
    "heure": ["09:30:00", "09:30:01", "09:30:02"],
    "bid": [99.99, 100.00, 99.98],
    "ask": [100.01, 100.03, 100.06]
})

# calcul spread , spread = ask - bid
cotations["spread"] = cotations["ask"] - cotations["bid"]
spread_precedent = cotations["spread"].shift(1)
cotations["median_precedent"] = spread_precedent.rolling(window=2).median() 
print(cotations.round(2))