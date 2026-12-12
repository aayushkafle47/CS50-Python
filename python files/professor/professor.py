import random


def main():
    level=get_level()
    score=0
    for i in range(10):
        x=generate_integer(level)
        y=generate_integer(level)
        correct=x+y
        attempts=0
        while attempts<3:
            try:
                answer=int(input(f'{x} + {y} ='))
                if answer==correct:
                    score=score+1
                    break
                else:
                    print('EEE')
                    attempts=attempts+1
                    continue
            except ValueError:
                print('EEE')
                attempts=attempts+1
                continue
        if attempts==3:
            print(f'{x} + {y} = {correct}')
            continue
    print('Score: ',score,sep='')



def get_level():
    while True:
        try:
            m=int(input('Level: '))
            if m in [1,2,3]:
                 return m
            else :
                 continue
        except ValueError:
            continue


def generate_integer(z):
    if z==1:
        return random.randint(0,9)
    elif z==2:
        return random.randint(10,99)
    else:
        return random.randint(100,999)

if __name__ == "__main__":
    main()
