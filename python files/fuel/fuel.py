
while True:
    ratio=input('Fraction: ').strip('')
    try :
        x,y=ratio.split('/')
        x=int(x)
        y=int(y)
        if y<=0 or x>y or x<0:
            continue
        break
    except ValueError or ZeroDivisionError:
        continue

per=float((x/y)*100)
if per>=99:
    print('F')
elif per<=1:
    print('E')
else :
    print(round(per),'%',sep='')
