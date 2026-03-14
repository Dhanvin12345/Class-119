stocks = ["reliances","infosys","tcs"]
prices = [4257,1426,7680]

new_dict = {stocks: prices for stocks, prices in zip(stocks,prices)}
print("\nhere the dictionary is{}".format(new_dict))