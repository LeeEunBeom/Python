import requests

def main():
     url = "https://jsonplaceholder.typicode.com/users"
     data = {"name": "Alice", "email": "alice@example.com"}
     resp = requests.post(url, json=data)

     print(resp.text)


if __name__ == '__main__':
    main()
