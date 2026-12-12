import sys
import random

from pyfiglet import Figlet
figlet = Figlet()
fonts=figlet.getFonts()


if len(sys.argv)==1:
    fchoice=random.choice(fonts)
elif len(sys.argv)==3 and sys.argv[1] in ['-f', '--font']:
    fchoice=sys.argv[2]
    if fchoice not in fonts:
        sys.exit('Invalid usage')
else:
    sys.exit('Invalid usage')
figlet.setFont(font=fchoice)
text=input('Input:')
print(figlet.renderText(text))

