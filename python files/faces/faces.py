def convert(emoticons):
    emoticons= emoticons.replace(':)','🙂')
    emoticons= emoticons.replace(':(','🙁')
    return emoticons
def main():
    text=input('Enter the text')
    print(convert(text))

main()
