import re
import sys


def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip):
    if re.search(r'^[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}\.[0-9]{1,3}$',ip):
        address=ip.split('.')
        for num in address:
            if int(num)<0 or int(num)>255:
                return False
            if int(num)!=0 and num.startswith('0'):
                return False
        return True
    else:
        return False
if __name__ == "__main__":
    main()
