import yfinance as yf
import os

# make folder for yf data
os.makedirs("data", exist_ok=True)

# downloads yf data as csv. keeps closing and adjusted close prices as separate columns
yf_data = yf.download("SPY", "1993-01-29", auto_adjust= False, multi_level_index= False)

# verify yf data exists
if(yf_data.empty):
    raise SystemExit("Error: Yahoo Finance Data is Empty")

# change adj close to adj_close 
yf_data = yf_data.rename(columns={"Adj Close": "Adj_Close"})

# load data into csv
yf_data.to_csv("data/SPY.csv")

# summarize data. uses .date() to remove the 00:00:00 time
print("Rows:", len(yf_data))
print("First date:", yf_data.index[0].date())
print("Last date:", yf_data.index[-1].date())