import sys
import requests

if len(sys.argv)!=2:
   
    sys.exit('Missing command-line argument')
try:
        bitcoin=float(sys.argv[1])
except ValueError:

        sys.exit('Command-line argument is not a number')
try:
    response=requests.get('https://rest.coincap.io/v3/assets/bitcoin?apiKey=b335b67954e4182a2ec679b2d37fe0956cbc446aa8f8ebd3a324295af8246d2e')
    data=response.json()['data']['priceUsd']
    data=float(data)
    price=bitcoin*data
    print(f'${price:,.4f}')

except requests.RequestException:
    sys.exit()


