moth=[
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]
while True:
    date=input('Date: ').strip('')
    try:
        if '/' in date:
            month,day,year=date.split('/')
            month=int(month)
            day=int(day)
            year=int(year)

        elif ',' in date:
            month,day,year=date.replace(',','').split(' ')
            day=int(day)
            year=int(year)
            for i in range(len(moth)):
                 if moth[i]==month:
                    month=i+1
                    break

        else: continue

        if month>12 or day>31:
             continue
        break
    except ValueError: continue
print(f'{year:04}-{month:02}-{day:02}')




