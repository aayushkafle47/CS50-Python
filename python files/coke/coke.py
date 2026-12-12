i=50
while i>0:
    print('Amount due:',i)
    coin=int(input('Insert coin: '))
    if coin not in[5,10,25]:
        continue
    i=i-coin
print('Change owed:',-i)
