class MyClass:
  def __init__(self) -> None:
    self._protected_variable = "This is a public variable"

  def _protected_method(self):
    print("This is a protected method")

my_class = MyClass()

print(my_class._protected_variable)

my_class._protected_method()