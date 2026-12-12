name=input('camelCase: ' ).strip()
print('snake_case: ',end='')
for s in name:
    if s.islower():
        print(s,end='')
    else:
        print('_',s.lower(),sep='',end='')
print('')
