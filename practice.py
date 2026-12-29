month_end_prices = [10, 11, 12, 11, 9, 8, 10, 12]

def get_average_price(month_end_prices, months):

    month_avg = (sum(month_end_prices[-months:]) / months)

    return month_avg



def is_price_within_avg(month_end_prices, months):
    
    curr_price = month_end_prices[-1]

    month_avg = get_average_price(month_end_prices, months)

    if(curr_price > month_avg):
        print("IN")
        return "IN"
    else:
        print("OUT")
        return "OUT"

for i in range(3, len(month_end_prices) + 1):
    is_price_within_avg(month_end_prices[:i], 3)    



