import sys
from tabulate import tabulate

def main():
    table=[]
    if len(sys.argv)==1:
        sys.exit('Too few command-line arguments')
    elif len(sys.argv)>2:
        sys.exit('Too many command-line arguments')
    elif not sys.argv[1].endswith('.csv'):
        sys.exit('Not a CSV file')
    else:
        try:
            with open(sys.argv[1]) as file:
                
                for lines in file:
                    name,small,large=lines.strip().split(',')
                    pizza={'name':name,'small':small,'large':large}
                    table.append(pizza)

                print(tabulate(table, headers='firstrow',tablefmt='grid'))
        except FileNotFoundError:
            sys.exit('File does not exist')


main()
