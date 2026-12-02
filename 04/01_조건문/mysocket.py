import socket

IP = "127.0.0.1"
PORT = 21

s = socket.socket()
s.connect((IP, PORT))
ans = s.recv(1024)
print(ans)

if 'vsFTPd 2.3.4' in str(ans):
    print('[  OK  ] vsftpd 2.3.4 - Backdoor Command Execution')
elif 'vsFTPd 3.0.3' in str(ans):
    print('[  OK  ] vsftpd 3.0.3 - Remote Denial of Service (DoS)')
else:
    print('[ FAIL ] FTP Server is not vulnerable')

s.close()
