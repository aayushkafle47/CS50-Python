def main():
    while True:
        try:
            value=input('Fraction: ').strip('')
            frac=convert(value)
            sign=gauge(frac)
            break
        except (ValueError, ZeroDivisionError):
            continue
    print(sign)
def convert(ratio):
        try :
            x,y=ratio.split('/')
            x=int(x)
            y=int(y)
        except (AttributeError,ValueError):
            raise ValueError
        if y==0:
            raise ZeroDivisionError
        if y<0 or x>y or x<0:
                raise ValueError
        per=round(float((x/y)*100))
        return per
def gauge(z):
    if z>=99:
        return 'F'
    elif z<=1:
        return 'E'
    else :
        return f'{z}%'

if __name__ == "__main__":
    main()

