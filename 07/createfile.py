import os

data = """반갑습니다. 
python 개발자 여러분 한살 더 드셨죠!
올 한해는... 행복한 가득한 한해가 되었으면 합니다."""

if os.path.isdir('/home/soldesk/test') == False:
    os.mkdir('/home/soldesk/test')

# 파일 생성
filename = '/home/soldesk/test/test.txt'
fd = open(filename, 'w')
fd.write(data)
fd.close()

# 파일 확인
print(open(filename).read())

# 파일 삭제
if os.path.isfile(filename) == True:
    os.remove(filename)
