import json

infile = 'seoul.json'
outfile = 'busan.json'
fd = open(infile, 'r')

data = json.load(fd)
print(data)
data['population'] = 9600000
print(data)

j_str = json.dumps(data)
print(j_str)

fd2 = open(outfile, 'w')
fd2.write(j_str)

fd.close()
fd2.close()