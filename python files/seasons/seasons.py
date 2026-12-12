from datetime import date
import re
import sys
import inflect
p = inflect.engine()


def main():
    result=date_func(input('Date of Birth:'))
    in_word=p.number_to_words(result, andword="")
    print(f'{in_word.capitalize()} minutes')

def date_func(time):
    try:

        y,m,d=read_date(time)
        birth_date=date(int(y),int(m),int(d))

    except :
        sys.exit('Invalid date')
    today_date=date.today()
    diff=today_date-birth_date
    minutes=diff.days*24*60

    return minutes
def read_date(t):
    time_split=re.search(r'^([0-9]{4})-([0-9]{2})-([0-9]{2})$',t)
    if time_split:
        year=time_split.group(1)
        month=time_split.group(2)
        day=time_split.group(3)
        return year,month,day

if __name__ == "__main__":
    main()
