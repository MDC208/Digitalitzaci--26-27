preus1 = {'pa': 1.2, 'llet': 0.9}
preus2 = {'formatge': 2.5, 'pa': 1.1}
preus_totals = {**preus1, **preus2}
print (preus_totals)

stock1 = {'pa': 10, 'llet': 5}
stock2 = {'formatge': 3, 'pa': 4}
stock = stock1.copy()
for clau, quantitat in stock2.items():
    stock[clau] = stock.get(clau, 0) + quantitat
print(stock)