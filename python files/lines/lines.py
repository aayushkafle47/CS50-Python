import sys

def main():
    if len(sys.argv)==1:
        sys.exit('Too few command-line arguments')
    elif len(sys.argv)>2:
        sys.exit('Too many command-line arguments')
    elif sys.argv[1].endswith('.py') is False :
        sys.exit('Not a Python file')
    else:
        try:
            num=0
            with open(sys.argv[1]) as file:
                for lines in file:
                    lines=lines.strip()
                    if not (lines.startswith('#') or lines==''):
                        num=num+1
            print(num)
        except FileNotFoundError:
            sys.exit('File does not exist')


main()
