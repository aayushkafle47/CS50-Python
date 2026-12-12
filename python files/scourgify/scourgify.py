import sys
import csv
table=[]
def main():

    if len(sys.argv)<=2:
        sys.exit('Too few command-line arguments')
    elif len(sys.argv)>3:
        sys.exit('Too many command-line arguments')
    elif not (sys.argv[1].endswith('.csv') or sys.argv[2].endswith('.csv')):
        sys.exit('Not a CSV file')
    else:
        try:
            with open(sys.argv[1]) as file:
                reader=csv.DictReader(file)
                for row in reader:
                    table.append({'name':row['name'],'house':row['house']})
            with open(sys.argv[2],'w',newline='') as doc:
                writer=csv.DictWriter(doc,fieldnames=['first','last','house'])
                writer.writeheader()
                for students in table:
                        last,first=students['name'].split(', ')


                        writer.writerow({'first': first,'last':last,'house': students['house']})
        except FileNotFoundError:
            sys.exit(f'Could not read {sys.argv[1]}')

main()
