class Node():
    def __init__(self, value):
        self.value = value
        self.next = None

class LinkedList():
    def __init__(self):
        self.head = None

    def pushback(self, value):
        new_node = Node(value)
        if not self.head:
            self.head = new_node
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = new_node
    
    def pop(self):
        if not self.head:
            return None
        if not self.head.next:
            value = self.head.value
            self.head = None
            return value
        second_last = self.head
        while second_last.next.next:
            second_last = second_last.next
        value = second_last.next.value
        second_last.next = None
        return value
    
    def __repr__(self):
        values = []
        current = self.head
        while current:
            values.append(str(current.value))
            current = current.next
        return ", ".join(values)
    
    def __getitem__(self, index):
        current = self.head
        count = 0
        while current:
            if count == index:
                return current.value
            count += 1
            current = current.next
        raise IndexError("Index out of range")
    
    def __len__(self):
        current = self.head
        count = 0
        while current:
            count += 1
            current = current.next
        return count
    
def fromFile(filename):
    ll = LinkedList()
    with open(filename, 'r') as f:
        for line in f:
            if line.startswith('From '):
                ll.pushback(line[5:].strip().split(' '))
    return ll


class Person:
    count = 0

    def __init__(self, name, age=0):
        self.name = name
        self.age = age
        Person.count += 1


    def __str__(self):
        return f'{self.name} - {self.age}'
    
def main():
    a = Person("Jane")
    b = Person('John', 10)
    print(a)
    print(b)
    print(Person.count)
    
if __name__ == "__main__":
    #main()
    fromFile("file.txt")
    