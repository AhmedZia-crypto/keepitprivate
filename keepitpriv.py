class KeepItPrivate:
    __privateVar = 100

    def __privMeth(self):
        print("Hello there !!")

    def hello(self):
        self.__privMeth()

obj1 = KeepItPrivate()
obj1.hello()
