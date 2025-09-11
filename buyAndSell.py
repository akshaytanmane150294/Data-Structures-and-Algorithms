
def buyandSell(arr):
    min_price = float('inf')
    max_price = 0
    
    for price in arr:
        if price < min_price:
            min_price = price
        else:
            profit = price - min_price
            if profit >  max_price:
                max_price = profit
    return max_price
        
    
print(buyandSell([7,1,5,3,6,4]))