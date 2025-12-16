class A:
    def show(self):
        print("in A show")
class B(A):
    pass
a1= B()
a1.show()