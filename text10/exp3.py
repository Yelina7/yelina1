# 任务3：多态
class Animal:
    def speak(self):
        pass


class Dog(Animal):
    def speak(self):
        print("汪汪！")


class Cat(Animal):
    def speak(self):
        print("喵喵！")


# 统一调用同名方法，表现不一样
def animal_say(animal):
    animal.speak()


d = Dog()
c = Cat()
animal_say(d)
animal_say(c)
