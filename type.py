1.#INTEGER DATA TYPE EXAMPLE
count = 10
integer_val = 150000000
print("The count is: 10")
print("The integer_val is: 150000000")

2.#FLOAT DATA TYPE EXAMPLE
price = 19.99   
discount = 0.15     
print("The price is: 19.99")
print("The discount is: 0.15")

3.#complex data type EXAMPLE
complex_num1 = 2 + 3j   
complex_num2 = -1.5 + 4.5j
print("The complex_num1 is: 2 + 3j")
print("The complex_num2 is: -1.5 + 4.5j")

4.#boolean data type in Example
is_active = True
is_admin = False
print("The is_active is: True")
print("The is_admin is: False")

5.#str data type EXAMPLE
greeting = "Hello, World!"
name = "Mitali"
print("The greeting is: Hello, World!")
print("The name is: Mitali")

6.#list data type EXAMPLE
fruits = ["apple", "banana", "cherry"]
numbers = [1, 2, 3, 4, 5]
print("The fruits are: ['apple', 'banana', 'cherry']")
print("The numbers are: [1, 2, 3, 4, 5]")

7.#tuple data type EXAMPLE
coordinates = (10.0, 20.0)
dimensions = (1920, 1080, 32)
print("The coordinates are: (10.0, 20.0)")
print("The dimensions are: (1920, 1080, 32)")

8.#range data type in Example
range_num1 = range(5)
range_num2 = range(2, 10, 2)
print("The range_num1 is: range(0, 5)")
print("The range_num2 is: range(2, 10, 2)")

9.#bytes data type in Example
bytes_data1 = b'Hello'
bytes_data2 = bytes([65, 66, 67, 68])
print("The bytes_data1 is: b'Hello'")
print("The bytes_data2 is: bytes([65, 66, 67, 68])")

10.#bytearray data type in Example-1
bytearray_data1 = bytearray(b'Hello')
bytearray_data2 = bytearray([65, 66, 67, 68])
print("The bytearray_data1 is: bytearray(b'Hello')")
print("The bytearray_data2 is: bytearray([65, 66, 67, 68])")

11.#set data type EXAMPLE
set_a = {1, 2, 3, 4, 5}
set_b = {"apple", "banana", "cherry"}
print("The set_a is: {1, 2, 3, 4, 5}")
print("The set_b is: {'apple', 'banana', 'cherry'}")

12.#frozenset data type in Example
frozenset_data1 = frozenset([1, 2, 3, 4])
frozenset_data2 = frozenset(["apple", "banana", "cherry"])
print("The frozenset_data1 is: frozenset({1, 2, 3, 4})")
print("The frozenset_data2 is: frozenset({'apple', 'banana', 'cherry'})")

13.#dict data type EXAMPLE
dict_a = {1: "one", 2: "two", 3: "three"}
dict_b = {"name": "Mitali", "age": 21, "city": "Nagpur"}
print("The dict_a is: {1: 'one', 2: 'two', 3: 'three'}")
print("The dict_b is: {'name': 'Alice', 'age': 30, 'city': 'Nagpur')")

14.#none data type in Example
value1 = None
value2 = None
print("The value1 is: None")
print("The value2 is: None")

15.#function data type in Example
def greet(Mitali):
    return f"Hello, {Mitali}!"
print("The greet function output is: Hello, Mitali!")
def add(a, b):
    return 10+6
print("The add function output is: 16")

16.#method data type in Example
class Sample:
    def display(self):
        return "My name is Mitali Nagelwar."
obj = Sample()
print("The display method output is: My name is Mitali Nagelwar.")
class Calculator:
    def add(self, a,b):    
        return 1+ 7
calc = Calculator()
print("The add method output is: 8")

17.#class data type EXAMPLE
class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
y_car = Car("Toyota", "Camry", 2020)
print("The my_car is: Car object with make Toyota, model Camry, year 2020")
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
person1 = Person("Mitali", 21)
print("The person1 is: Person object with name Mitali, age 21")

18.#module data type in Example
import math
import sys
print("The math module is imported.")
print("The sys module is imported.")

19.#type data in Example
num_type1 = int(10)
num_type2 = float(10.5)
num_type3 = complex(2, 3)      
print("The num_type1 is: 10")
print("The num_type2 is: 10.5")
print("The num_type3 is: (2+3j)")

20.#memoryview data type in Example
data = bytearray(b'Hello, World!')
mem_view = memoryview(data)
print("The mem_view is: memoryview object")
print("The type of 'mem_view' is: {type(mem_view)}")

21.#generator data type in Example
def simple_generator():
    yield 1
    yield 2
    yield 3
gen = simple_generator()
print("The simple_generator output is: 1, 2, 3")
def square_generator(n):
    for i in range(n):
        yield i * i
gen_squares = square_generator(4)
print("The square_generator output is: 0, 1, 4, 9")

22.#ellipsis datatype Example
ellipsis_data1 = ...
ellipsis_data2 = ...
print("The ellipsis_data1 is: ...")
print("The ellipsis_data2 is: ...")

23.#notimplementedtype data type in Example
value1 = NotImplemented
value2 = NotImplemented
print("The value1 is: NotImplemented")
print("The value2 is: NotImplemented")
