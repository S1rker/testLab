class Parrot:
    def fly(self):
        print("parrot can fly")

    def swim(self):
        print("parrot can't swim")

    def talk(self):
        print("Parrot can talk")




class Penguin:
    def fly(self):
        print("Penguin can't fly")

    def swim(self):
        print("Penguin can swim.")

def main():

    obj = [Penguin(),Parrot()]
    i=0
    for i in range(len(obj)):
        try:
            obj[i].__getattribute__("talk")
            obj[i].talk
            print("thing")
        except: 
            print("doesn't have one")
main()