# Defining a class in Python
class Person:
    pass

# Adding attributes and methods to the class
class Person:
    name = "Paul"
    age = 30

    def greet(self):
        print(f"Hello, my name is {self.name} and I am {self.age} years old.")

# Creating an instance of the Person class
person1 = Person()

# Accessing attributes and methods of the instance
print("Hello, my name is %s." % person1.name)
print("I am %d years old." % person1.age)
person1.greet()

# Modifying attributes of the instance
person1.name = "John"
person1.age = 25
print("Hello, my name is %s." % person1.name)
print("I am %d years old." % person1.age)
person1.greet()

# This shows that each instance of the class has its own set of attributes, and modifying one instance does not affect the other.
# Creating another instance of the Person class
person2 = Person()
print("Hello, my name is %s." % person2.name)
print("I am %d years old." % person2.age)
person2.greet()



# The class can also have a constructor method to initialize the attributes when creating an instance
class Person:
    def __init__(self, name, age, contact_info="Unknown", occupation="Unknown", nationality="Unknown"):
        self.name = name
        self.age = age
        self.contact_info = contact_info
        self.occupation = occupation
        self.nationality = nationality
    
    def about_me(self):
        print(f"Hello, my name is {self.name}. I am {self.age} years old. You can contact me at {self.contact_info}. I work as a {self.occupation} and I am from {self.nationality}.")

# Creating an instance of the Person class with the constructor
person3 = Person("John", 25, "john@example.com", "Software Engineer", "USA")
person3.about_me()

# Creating another instance of the Person class with the constructor
person4 = Person("Grace", 28, "grace@example.com", "Data Scientist", "UK")
person4.about_me()

# This demonstrates how we can create multiple instances of the same class with different attributes and how we can use methods to provide information about each instance.
# We can also have default values for the attributes in the constructor, so that if we don't provide a value for an attribute when creating an instance, it will use the default value.
person5 = Person("Alice", 22)
person5.about_me()

# This shows that if we don't provide values for contact_info, occupation, and nationality when creating the instance person5, it will use the default values of "Unknown".
# We can also modify the attributes of an instance after it has been created, and this will not affect other instances of the same class.
person5.contact_info = "alice@example.com"
person5.occupation = "Graphics Designer"
person5.nationality = "Canada"
person5.about_me()

# This shows that we can modify the attributes of person5 without affecting the attributes of person3 or person4, which are instances of the same class. Each instance has its own set of attributes and methods.
# In summary, classes in Python allow us to create our own data types and define the attributes and behaviors of those data types. We can create multiple instances of a class, each with its own set of attributes and methods, and we can modify those attributes and methods as needed.
# This is a fundamental concept in object-oriented programming and is essential for creating complex and reusable code.
# We can also have class variables that are shared among all instances of the class, and instance variables that are unique to each instance. This allows us to create more complex data structures and behaviors in our classes.
# For example, we can have a class variable that keeps track of the number of instances of the class that have been created, and an instance variable that keeps track of the name of each instance.
class Person:
    num_people = 0  # class variable to keep track of the number of instances

    def __init__(self, name, age):
        self.name = name  # instance variable for the name of the person
        self.age = age    # instance variable for the age of the person
        Person.num_people += 1  # increment the class variable when a new instance is created

    def about_me(self):
        print(f"Hello, my name is {self.name} and I am {self.age} years old.")

# Creating instances of the Person class
person6 = Person("Bob", 27)
person7 = Person("Eve", 30)
person6.about_me()
person7.about_me()
print(f"Total number of people created: {Person.num_people}")

# This shows that the class variable num_people is shared among all instances of the Person class, and it keeps track of the total number of instances that have been created. Each instance has its own name and age, which are instance variables.
# In conclusion, classes in Python are a powerful way to create custom data types and define the attributes and behaviors of those data types. They allow us to create complex and reusable code, and they are a fundamental concept in object-oriented programming.

# We can also have inheritance in classes, where a child class can inherit attributes and methods from a parent class, and we can override those attributes and methods in the child class to provide specific behavior. This allows us to create more specialized classes that still share common functionality with the parent class.
# For example, we can have a parent class called Animal and a child class called Dog that inherits from the Animal class. The Dog class can override the speak method to provide a specific implementation for dogs.

class Animal:
    def __init__(self, name):
        self.name = name
    
    def speak(self):
        print(f"{self.name} makes a sound.")

class Dog(Animal):
    def speak(self):
        print(f"{self.name} barks.")

# Creating an instance of the Dog class
dog1 = Dog("Buddy")
dog1.speak()  # This will call the speak method of the Dog class, which overrides the speak method of the Animal class
# This shows that the Dog class inherits from the Animal class, and it overrides the speak method to provide a specific implementation for dogs. When we call the speak method on an instance of the Dog class, it uses the overridden method in the Dog class instead of the method in the Animal class. This is an example of polymorphism in object-oriented programming.
# In summary, classes in Python allow us to create custom data types with attributes and methods, and they support concepts like inheritance and polymorphism, which are essential for creating complex and reusable code in object-oriented programming.
# We can also have multiple inheritance, where a child class can inherit from multiple parent classes, and we can use the super() function to call methods from the parent classes. This allows us to create even more complex class hierarchies and behaviors.
# For example, we can have a parent class called Vehicle and another parent class called Electric, and a child class called ElectricCar that inherits from both Vehicle and Electric.   

class Vehicle:
    def __init__(self, name, make):
        self.name = name
        self.make = make

    def drive(self):
        print(f"{self.name} is driving.")


class Electric:
    def __init__(self, battery_capacity):
        self.battery_capacity = battery_capacity
    
    def charge(self):
        print(f"Charging the battery with capacity {self.battery_capacity} kWh.")


class ElectricCar(Vehicle, Electric):
    def __init__(self, name, make, battery_capacity):
        Vehicle.__init__(self, name, make) # Initialize the Vehicle part of the class
        Electric. __init__(self, battery_capacity) # Initialize the Electric part of the class

# Creating an instance of the ElectricCar class
electric_car1 = ElectricCar("Tesla Model 3", "Tesla", 75)
electric_car1.drive()  # This will call the drive method from the Vehicle class
electric_car1.charge()  # This will call the charge method from the Electric class
# This shows that the ElectricCar class inherits from both the Vehicle and Electric classes, and it can use methods from both parent classes. We use the super() function to call the __init__ methods of both parent classes to initialize the attributes of the ElectricCar class. This is an example of multiple inheritance in Python.
# In conclusion, classes in Python are a powerful tool for creating custom data types and defining the attributes and behaviors of those data types. They support concepts like inheritance, polymorphism, and multiple inheritance, which allow us to create complex and reusable code in object-oriented programming. Understanding how to use classes effectively is essential for writing efficient and maintainable code in Python.

# We can also have class methods and static methods in classes. Class methods are methods that are bound to the class and not the instance, and they can access class variables. Static methods are methods that do not have access to the instance or class variables, and they are defined using the @staticmethod decorator.
# For example, we can have a class method that returns the total number of instances of the class, and a static method that performs a utility function related to the class.

class Person:
    num_people = 0  # class variable to keep track of the number of instances

    def __init__(self, name, age):
        self.name = name  # instance variable for the name of the person
        self.age = age    # instance variable for the age of the person
        Person.num_people += 1  # increment the class variable when a new instance is created

    @classmethod
    def get_num_people(cls): # class method to return the total number of instances
        return cls.num_people #cls is a reference to the class itself, and we can access class variables using cls

    @staticmethod
    def is_adult(age):
        return age >= 18

# Creating instances of the Person class
person8 = Person("Charlie", 20)
person9 = Person("Dave", 17)

print(Person.get_num_people())  # This will print the total number of instances of the Person class

# This will check if the ages of person8 and person9 are considered adult using the static method
print(f"{person8.name} is an adult: {Person.is_adult(person8.age)}")
print(f"{person9.name} is an adult: {Person.is_adult(person9.age)}")
# This shows that the class method get_num_people can access the class variable num_people to return the total number of instances of the Person class, while the static method is_adult can perform a utility function without needing access to any instance or class variables. This demonstrates the use of class methods and static methods in Python classes.

# In summary, classes in Python are a fundamental concept in object-oriented programming that allow us to create custom data types with attributes and methods. They support various features such as inheritance, polymorphism, multiple inheritance, class methods, and static methods, which enable us to create complex and reusable code. Understanding how to use classes effectively is essential for writing efficient and maintainable code in Python.

# We can also have properties in classes, which allow us to define methods that can be accessed like attributes. This is useful for creating computed attributes or for adding validation when setting attribute values. We can use the @property decorator to define a property, and we can also define a setter method using the @property_name.setter decorator.

class Person:
    def __init__(self, name, age):
        self._name = name  # Using a leading underscore to indicate that this is a private attribute
        self._age = age

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if isinstance(value, str) and value:
            self._name = value
        else:
            raise ValueError("Name must be a non-empty string.")

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if isinstance(value, int) and value >= 0:
            self._age = value
        else:
            raise ValueError("Age must be a non-negative integer.")

# Creating an instance of the Person class
person10 = Person("Eve", 25)
print(person10.name)  # This will call the name property method
print(person10.age)   # This will call the age property method

# Setting new values for the name and age properties
person10.name = "Evelyn"
person10.age = 26
print(person10.name)  # This will call the name property method again to get the updated name
print(person10.age)   # This will call the age property method again to get the updated
# This shows that we can use properties to define methods that can be accessed like attributes, and we can add validation logic in the setter methods to ensure that the values being set are valid. This is a powerful feature of Python classes that allows us to create more robust and maintainable code.
# In conclusion, classes in Python are a powerful tool for creating custom data types and defining the attributes and behaviors of those data types. They support various features such as inheritance, polymorphism, multiple inheritance, class methods, static methods, and properties, which enable us to create complex and reusable code in object-oriented programming. Understanding how to use classes effectively is essential for writing efficient and maintainable code in Python.

# We can also have special methods in classes, which are methods that have special names and are used to define the behavior of the class in certain situations. For example, the __str__ method is used to define the string representation of an instance of the class, and the __repr__ method is used to define a more detailed string representation that can be used for debugging.
# dunder methods, as they are often called, allow us to define how our classes behave in certain situations, such as when we print an instance of the class or when we use the repr() function on an instance of the class. This can be very useful for creating more user-friendly and informative representations of our classes, which can help with debugging and understanding the behavior of our code.
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"{self.name} is {self.age} years old."

    def __repr__(self):
        return f"Person(name='{self.name}', age={self.age})"

# Creating an instance of the Person class
person11 = Person("Frank", 40)
print(person11)  # This will call the __str__ method to get the string representation of the instance
print(str(person11)) # This will also call the __str__ method to get the string representation of the instance
print(repr(person11)) # This will call the __repr__ method to get a more detailed string representation of the instance
# This shows that the __str__ method provides a user-friendly string representation of the instance, while the __repr__ method provides a more detailed string representation that can be useful for debugging. Special methods like these allow us to define how our classes behave in certain situations, and they are an important part of creating robust and maintainable code in Python.
# In summary, classes in Python are a fundamental concept in object-oriented programming that allow us to create custom data types with attributes and methods. They support various features such as inheritance, polymorphism, multiple inheritance, class methods, static methods, properties, and special methods, which enable us to create complex and reusable code. Understanding how to use classes effectively is essential for writing efficient and maintainable code in Python.

# We can also have operator overloading in classes, which allows us to define how operators like +, -, *, /, etc. behave when applied to instances of the class. This is done by defining special methods such as __add__, __sub__, __mul__, __truediv__, etc. in the class.
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        if isinstance(other, Vector):
            return Vector(self.x + other.x, self.y + other.y)
        return NotImplemented

    def __sub__(self, other):
        if isinstance(other, Vector):
            return Vector(self.x - other.x, self.y - other.y)
        return NotImplemented

    def __mul__(self, scalar):
        if isinstance(scalar, (int, float)):
            return Vector(self.x * scalar, self.y * scalar)
        return NotImplemented

    def __truediv__(self, scalar):
        if isinstance(scalar, (int, float)) and scalar != 0:
            return Vector(self.x / scalar, self.y / scalar)
        return NotImplemented

    def __str__(self):
        return f"Vector({self.x}, {self.y})"

# Creating instances of the Vector class
vector1 = Vector(2, 3)
vector2 = Vector(4, 5)

# Using operator overloading to perform operations on the vectors
vector_sum = vector1 + vector2
vector_diff = vector1 - vector2
vector_scaled = vector1 * 2
vector_divided = vector1 / 2
print(vector_sum)      # This will call the __add__ method
print(vector_diff)     # This will call the __sub__ method
print(vector_scaled)   # This will call the __mul__ method
print(vector_divided)  # This will call the __truediv__ method
# This shows that we can define how operators behave when applied to instances of our classes by implementing the appropriate special methods. This allows us to create classes that can be used in a more natural and intuitive way, and it is an important aspect of creating robust and maintainable code in Python.
# In conclusion, classes in Python are a powerful tool for creating custom data types and defining the