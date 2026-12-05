from abc import ABC,abstractmethod
class Animal(ABC):
    def move(self):
        pass
class human(Animal):
    def move(self):
        print("I can walk and run")
class snake(Animal):
    def move(self):
        print("I can crawl")
class dog(Animal):
    def move(self):
        print("I can bark")
class cat(Animal):
    def move(self):
        print("I can meow")

R=human()
R.move()
S=snake()
S.move()
D=dog()
D.move()
C=cat()
C.move()
        
    
