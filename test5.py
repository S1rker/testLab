def search(item, key):
    low = 0
    high = len(item) - 1

    while low <= high:
        mid = (low + high) // 2
        if key == item[mid]:
            return mid
        elif key < item[mid]:
            high = mid - 1
        elif key > item[mid]:
            low = mid + 1
        
    return -1

#891 254
#8 91 2 54
#8 9 1 2 5 4
#8 19 2 45
#189 245
#124589

if __name__ == "__main__":
    '''
    thing = [1,2,3,4,5,6,7,8,9,10]
    index = search(thing, 4)
    print(thing[index])'''