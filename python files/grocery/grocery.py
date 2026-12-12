def main():
    items={}
    while True:
        try:
            item=input('').upper().strip()
            if item in items:
                items[item]=items[item]+1
            else:
                items[item]=1
            continue
        except EOFError:
            break
    for item in sorted(items):
        print(items[item],item)
main()

