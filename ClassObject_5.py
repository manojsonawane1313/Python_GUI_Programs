class animal:
    def eat(self):
        print("eating....")
        
        class dog(animal):
            def bark(self):
                print("barking")
                obj=dog()
                obj.eat()
                obj.bark()
            