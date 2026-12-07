#. Local Scope
def my_function():
    x = 10
    print(x)

my_function()

# Global Scope
x = 100

def my_function():
    print(x)

my_function()
print(x)



count=0
def add():
    global count
    count += 1
    add()
    print(count) 
#Using the global keyword 

count = 0

def add():
    global count
    count += 1

add()
add()
add()

print(count)


# Nested Function Scope
def outer():
    print("This is outer function")

    def inner():
        print("This is inner function")

    inner()

outer()