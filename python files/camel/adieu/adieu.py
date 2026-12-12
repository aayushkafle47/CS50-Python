import inflect
p=inflect.engine()
name=[]
while True:
    try:
        name.append(input('Name: '))
        continue
    except EOFError:
        print()
        break
print('Adieu, adieu, to',p.join(name))

