def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
        #max 6 characters and min 2
    length=len(s)
    if not 2<=length<=6: return False

# first two letters
    i=0
    while i<=1:
        if not s[i].isalpha():return False
        i=i+1


#numbers must be at end
    l = 0
    while l < length - 1:
        if s[l].isdigit() and s[l + 1].isalpha(): return False
        l = l + 1
     #characters must be alphabet or digits and first number not zero
    k=0
    while k<=length-1:
        if s[k].isdigit():
            if k==length-2 and s[k]=='0': return False
            k=k+1
        elif s[k].isalpha():
            k=k+1
        else:
            return False



    return True
if __name__ == "__main__":
    main()

