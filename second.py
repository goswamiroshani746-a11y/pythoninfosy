
# Create a dictionary
daily_price = {'company': 'Qurstive', 'price': 245}

# Update price with a list
daily_price['price'] = [190, 195, 193, 182, 210]

print(daily_price)

# Delete price key
del daily_price['price']
print(daily_price)


# Get all key-value pairs in tuple format
stock = {'company': 'Qurstive', 'price': 245, 'ERDA': 1000}

print(stock.items())

# Return all values from dictionary
print(stock.values())



stock = {'company': 'Lunch', 'price': 245}

# Get all values and convert into a list
result = list(stock.values())

print(result)
stock.pop('price')
print(stock)
stock.clear()
print(stock)




text = "A futures contract is a derivative but the futures exchange doesn't call them derivatives they call them futures"

words = text.split()

word_count = {}

for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

print(word_count)
