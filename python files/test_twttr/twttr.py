
def main():
    text=input('Input: ')
    print(shorten(text),sep='',end='')
    print()

def shorten(word):
    result=''
    for letter in word:
        if letter not in ['a','e','i','o','u','A','E','I','O','U']:
            result=result+letter
        else :
            continue
    return result

if __name__ == "__main__":
    main()




