# 사용자로부터 메세지를 입력 받고, 입력 받은 문자열의 길이를 출력하는 프로그램을 만들어봅시다
# msg = input('메세지 입력: ')
# msgLen = len(msg)
# print(f'msgLen: {msgLen}')

# fruits = ['사과', '포도', '수박', '참외', '배', '자두', '복숭아', '바나나']
# print(f'fruits = {fruits}')
# print(f'type of fruits: {type(fruits)}')

# attendList = ['이순철', '김병헌', '김민우', '박찬호', '김민태']
# print(f'attendList: {attendList}')
# print(f'type of attendList: {type(attendList)}')

# numbers = [1,2,3,4,5]
# print(f'numbers: {numbers}')
# print(f'numbers lenght: {len(numbers)}')     # 데이터 길이 값 -> 5


# numbers = [1, 2, 3, 4, 5, 6]
# print(f'numbers: {numbers}')
# print(f'numbers lenght: {len(numbers)}')      # 데이터 길이 값 -> 6

# numbers = [1,2,3,4,5,6,7,8,9,10,11,12,13,14]
# # 데이터 조회:
# print(f'데이터 조회: {numbers[11]}')

# print(f'마지막 데이터 조회: {numbers[len(numbers)-1]}')

# balls = ['야구공', '축구공', '탁구공', '골프공', '농구공']
# print(f'{balls[0]}')

# for idx, item in enumerate(balls):
#     print(f'item: {item}, index: {idx}')

# balls = ['야구공', '축구공', '탁구공', '골프공', '농구공']
# i = 0
# while i < len(balls):    #balls의 길이가 작을때까지 계속 반복해줘
#     print(f'item: {balls[i]}, index: {i}')
#     i += 1

# num = [1,2,3,4,5,6,7,8,9,1,2,3,4,5,6]
# print(f'num lenght: {num[len(num)-1]}')  # 마지막 데이터 값 출력하기

# sports = ['baseball',' baketball', 'tennis', 'golf', 'soccer']
# lenVar = len(sports)-1
# print(sports[lenVar])

languages = ['c/c++', 'c#', 'python', 'java']
for idx, str in enumerate(languages):
    if str == 'python':
        print(f'python: {idx}')
