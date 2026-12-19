def knapsack(price, wt, W):
    n=len(price)
    ratio=[]
    for i in range(n):
        ratio.append((price[i]/wt[i], price[i], wt[i], i))
    ratio.sort(key = lambda x: x[0], reverse=True)
    profit=0 
    items=[]
    for ratio, p, w, i in ratio:
        if W>=w:
            profit+=p
            W-=w
            items.append(i)
        else:
            profit+=ratio*W
            items.append(i)
            break
    return profit, items
prices = [60, 100, 120, 80, 90, 150]
wt=[10, 20, 30, 40, 50, 60]
result=knapsack(prices, wt, 50)
print("Maximum profit:", result[0])
print("Items included:", result[1])