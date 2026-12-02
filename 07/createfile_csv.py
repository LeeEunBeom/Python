#!/usr/bin/python

data="""id, name, pass
1, lee, soldesk1.
2, kim, soldesk2.
3, park, soldesk3."""

def main():
    file = 'test.csv'
    with open(file, 'w') as fd:
        fd.write(data)

    print(open(file).read())

    filecontent = open(file).readlines()
    output = []
    for line in filecontent:
        newline = line.rstrip().split(', ')
        if newline[0] == '3':
            # print(newline[0], newline[2])
            newline[2] = 'pass1.'
        output.append(newline)
    print(output)

    file2 = 'test2.csv'
    with open(file2, 'w') as fd:
        for line in output:
            fd.write(', '.join(line) + '\n')

    print(open(file2).read())

if __name__ == '__main__':
    main()