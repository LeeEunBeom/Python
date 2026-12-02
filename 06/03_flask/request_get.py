#!/usr/bin/python

import requests

def main():
    url = 'https://jsonplaceholder.typicode.com/users'
    resp = requests.get(url)

    print(resp.headers)
    print(resp.text)
    print(resp.status_code)
    print(resp.json())

if __name__ == '__main__':
    main()