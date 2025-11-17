class student:
    def __init__(self, age, name):
        self.__age = age
        self.__name = name
        print("thing")


        self.__set_age(self.__age)


    def get_name(self):
        return self.__name
    
    def get_age(self):
        return self.__age

    def __set_age(self, age):
        if age > 0:
            self.__age = age
        else:
            self.__age = 0

    def grow_older(self):
        self.__age += 1