import re
import sys


def main():
    print(convert(input("Hours: ")))

def convert(s):
    time=re.search(r'^([0-9]{1,2}):?([0-5][0-9])? ([AP][M]) to ([0-9]{1,2}):?([0-5][0-9])? ([AP][M])$',s)
    if time:
        if int(time.group(1))>12 or int(time.group(4))>12:
            raise ValueError
        start=newformat(time.group(1),time.group(2),time.group(3))
        end=newformat(time.group(4),time.group(5),time.group(6))
        return (f'{start} to {end}')


    else:
        raise ValueError
def newformat(hour,minute,M):
    h=int(hour)
    m=int(minute or 0)
    if M=='AM' :
        if h==12:
            h=0
        return f'{h:02}:{m:02}'
    elif M=='PM' :
        if h!=12:
            h=h+12
        return f'{h:02}:{m:02}'


if __name__ == "__main__":
    main()
