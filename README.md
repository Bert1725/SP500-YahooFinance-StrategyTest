# SP500-YahooFinance-StrategyTest
This project tests whether the following buy/sell rule can beat simply holding the S&amp;P500:

At the end of each month, compare SPY's price to the average of its last 10 month-end prices (adjusted for dividends). If the current end-of-month price is above the 10-month average, move balance from cash into SPY (or continue holding SPY). If current price is below the 10-month average, sell SPY into cash and wait for next month's end to check the rule again.

I used 33 years of Yahoo Finance data (Jan 1994 to Dec 2026) to simulate both buying and holding SPY and the strategy, using a starting balance of $10,000. Here are the results:

| | Buy and hold | Strategy |
|---|---|---|
| Final balance | $277,558 | $167,621 |
| Yearly return | 10.6% | 8.9% |
| Worst drop | -55.2% | -27.7% |

## Conclusion: 
No, the returns of the strategy could not beat buying and holding the S&P500. Despite buying and holding having 1.7 percentage points more return per year, though, the strategy had much less risk, cutting the worst simulated balance drop about in half (49.8%).

## How Trades Work:
* Trades happen at the close of the following day after the signal to prevent look-ahead bias. If look-ahead bias did exist, the strategy could react to a
signal using future data that it would not have truly been able to see in that moment. 

* Each trade taken for the strategy costs 0.05% to simulate the bid/ask spread of the market.

## Limits:
* No interest gained on cash while it sits out; Normally, cash sitting in a savings account or money market fund earns interest. During long periods of the strategy staying in cash, this makes the strategy look slightly worse than it would be.

* No taxes involved; Selling at a profit usually involves paying tax during tax season each year. The strategy sells from time to time, and buy and hold never does, so this makes the strategy look better than it would be.D


[See the charts here](results.ipynb)


