import os

help_mess = '''
Commands may be abbreviated.  Commands are:

!		debug	    mdir		sendport	site
$		dir		    mget		put		    size
account	disconnect	mkdir		pwd		    status
append	exit		mls		    quit	    struct
ascii	form		mode		quote		system
bell	get		    modtime		recv		sunique
'''

def help():
    print(help_mess)

def ls():
    os.system('ls -l')

def error():
    print('?Invalid command')
    pass

while True:
    CMD = input('ftp> ')
    if CMD == 'help':
        help()
    elif CMD == 'ls' or CMD == 'dir':
        ls()
    elif CMD == 'quit':
        break
    else:
        error()