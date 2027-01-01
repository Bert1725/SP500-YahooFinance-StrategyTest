import pandas as pd

# load the SPY dataframe and make the index the date column. Also convert dates from string to datetime
spy_df = pd.read_csv("data/SPY.csv", index_col="Date", parse_dates=True)

# group date index column by month
spy_grouped = spy_df.groupby(spy_df.index.to_period('M'))

# makes df of the final-day-row of each month
last_day = spy_grouped.tail(1)

# gets todays year/month
todays_month = pd.Timestamp.today().to_period('M')

# checks if today's year/month matches the currentmost year/month in the data. If yes, that month does not have a month-end close value yet and is dropped.
if (todays_month == last_day.index[-1].to_period('M')):
    last_day = last_day.drop(last_day.index[-1])

# make an average column that gets the 10 month close average
last_day["Average"] = last_day["Adj_Close"].rolling(10).mean()

# drop the first 9 rows of NA average values (these are NA because not enough month-close values existed yet for a 10month close average to exist)
last_day = last_day.dropna()

# make the signal column that checks if SPY's end-of-month adjusted close is greater than the 10mo rolling average
last_day["Signal"] = last_day["Adj_Close"] > last_day["Average"]

# ---------- backtest ------------

# create a daily percent change column for SPY adjusted close price
spy_df["Return"] = spy_df["Adj_Close"].pct_change() * 100

# Create a position column for spy_df. Start with the closing month dataframe and get the T/F signal column. Next, convert T/F values into 1 and 0. 
# On the next line, use ffill() to fill every NaN value for spy_df["Position"] (ie, every day that isnt an end-of-month close value) with the most recent signal.
# This basically says, keep holding SPY or keep holding cash until the next signal that says otherwise. Finally, use shift(2) to delay signal action by 2 days to 
# account for learning the signal on the month-end close day (first day delay), then buying/selling at the CLOSE of the following day (second day delay).

spy_df["Position"] = last_day["Signal"].astype(int)
spy_df["Position"] = spy_df["Position"].ffill().shift(2)

# start backtest in 1994. end at the end of existing data
spy_df = spy_df.loc["1994":]

# in the backtest loop, a .05% cost is simulated on buys/sells for trading costs. The line below starts the loop at the first day's own
# position to avoid charging for a trade that never occurred.
prev_position = spy_df["Position"].iloc[0]

# starting balances for the strategy and for buy and hold
strategy_balance = 10000
buy_hold_balance = 10000

# variables to get worst drop % for buy and hold and the strategy\
peak_buy_hold = 10000
worst_drop_buy_hold = 0

peak_strategy = 10000
worst_drop_strategy = 0

# lists to hold daily balances for srategy and buy and hold
strategy_history = []
buy_hold_history = []

# backtest loop
for row in spy_df.itertuples():
    # buying and holding SPY 
    buy_hold_balance = buy_hold_balance * (1 + (row.Return / 100))
    
    # store daily balance of buy/hold 
    buy_hold_history.append(f"${buy_hold_balance:,.2f}")

    # peak buy hold
    if(buy_hold_balance > peak_buy_hold):
        peak_buy_hold = buy_hold_balance

    # worst drop buy/hold. asks, how far is price below the highest peak
    if(((buy_hold_balance / peak_buy_hold) - 1) < worst_drop_buy_hold):
        worst_drop_buy_hold = ((buy_hold_balance / peak_buy_hold) - 1)

    # checks if a signal occurs (price above 10/month avg) to buy
    if (row.Position == 1):
        strategy_balance = strategy_balance * (1 + (row.Return / 100))

    # simulating 0.05% cost each buy or sell
    if (row.Position != prev_position):
        strategy_balance = strategy_balance * (1 - 0.0005)
    
    # store daily balance of strategy
    strategy_history.append(f"${strategy_balance:,.2f}")

    # peak strategy
    if(strategy_balance > peak_strategy):
            peak_strategy = strategy_balance

    # worst drop strategy
    if(((strategy_balance / peak_strategy) - 1) < worst_drop_strategy):
            worst_drop_strategy = ((strategy_balance / peak_strategy) - 1)

    # changes prev_position to the current row's position to update logic for .05% cost if-statement
    prev_position = row.Position

spy_df["Buy_Hold_Balance"] = buy_hold_history
spy_df["Strategy_Balance"] = strategy_history

print(f"\nStrategy = ${strategy_balance:,.0f}. Buy and hold = ${buy_hold_balance:,.0f}\n")

# find years between first and last day 
years = (spy_df.index[-1] - spy_df.index[0]).days / 365.25

# get average yearly return % for strategy and buy hold
strategy_yearly = pow((strategy_balance / 10000), 1 / years) - 1
buy_hold_yearly = pow((buy_hold_balance / 10000), 1 / years) - 1

print(spy_df)

print(f"Buy and hold average yearly % return: {buy_hold_yearly:.3%}")
print(f"Strategy average yearly % return: {strategy_yearly:.3%}\n")

print(f"Worst Drop % for buy/hold: {worst_drop_buy_hold:.3%}")
print(f"Worst Drop % for strategy: {worst_drop_strategy:.3%}\n")

