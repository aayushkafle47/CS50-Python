import re
import sys


def main():
    print(parse(input("HTML: ")))


def parse(s):
    if re.search(r'^<iframe.*><\/iframe>',s):
        url=re.search(r'http(s)?:\/\/(www\.)?youtube\.com\/embed\/([a-zA-Z0-9]+)',s)
        if url:
            new_url=url.group(3)
            return 'https://youtu.be/' +url.group(3)


if __name__ == "__main__":
    main()
