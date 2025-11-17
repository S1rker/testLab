def file():
    with open("listOfNums.txt", 'w') as rd:
        for i in range(500):
            if i < 10:
                rd.write(f'{i+1},    ')
            elif i < 100:
                rd.write(f'{i+1},   ')
            elif i >= 100:
                rd.write(f'{i+1},  ')
            if (i + 1) % 10 == 0:
                rd.write('\n')

if __name__ == '__main__':
    file()