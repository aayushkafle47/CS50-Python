def convert(time):
     x,y=time.strip().split(':')
     x=float(x)
     y=float(y)
     return x+y/60

def main():
    time=input('What time is it?')
    t=convert(time)
    if 8>=t>=7:
        print('Breakfast time')
    elif 13>=t>=12:
        print('Lunch time')
    elif 19>=t>=18:
        print('Dinner time')
if __name__ == "__main__":
    main()

