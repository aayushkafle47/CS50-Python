import re
import sys


def main():
    print(count(input("Text: ")))


def count(s):
    um_list=re.findall(r'\bum\b',s,re.IGNORECASE)
    repeat=0
    for i in um_list:
        repeat+=1
    return int(repeat)
if __name__ == "__main__":
    main()
