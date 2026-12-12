import sys
from PIL import Image, ImageOps
import os

def check():
    if len(sys.argv)<3:
            sys.exit('Too few command-line arguments')
    if len(sys.argv)>3:
        sys.exit('Too many command-line arguments')
    name,ext1=os.path.splitext(sys.argv[1])
    name2,ext2=os.path.splitext(sys.argv[2])
    if ext1.lower() not in ['.jpg','.jpeg','.png']:
            sys.exit('Invalid input')
    if ext2.lower() not in ['.jpg','.jpeg','.png']:
            sys.exit('Invalid Output')
    if ext1.lower()!=ext2.lower():
         sys.exit('Input and output have different extensions')

def image_work():
    #pic
    try:
        picture=Image.open(sys.argv[1])
    except FileNotFoundError:
         sys.exit('Input does not exist')
    #shirt
    shirt= Image.open('shirt.png')
    size_shirt=shirt.size

    resize_pic=ImageOps.fit(picture,size_shirt)
    resize_pic.paste(shirt,shirt)
    resize_pic.save(sys.argv[2])


def main():
    check()
    image_work()

main()

