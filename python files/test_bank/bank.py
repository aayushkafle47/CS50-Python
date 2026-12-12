

def main():
    word= input('Greetings:')
    if value(word)==0:
        print('$0')
    elif value(word)==20:
        print('$20')
    elif value(word)==100:
        print('$100')


def value(text):
    greeting=text.lower().strip()
    if greeting.startswith('hello'):
        return 0
    elif greeting.startswith('h'):
        return 20
    else :
        return 100


if __name__ == "__main__":
    main()
