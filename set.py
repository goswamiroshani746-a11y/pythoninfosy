
# Create a set
companies = {"Google", "Microsoft", "Apple", "Amazon", "Facebook"}

print(companies)
print(type(companies))



#consider  the  list  [12,45,65,65,87,98,65]
#convert  the  above  list  to a  set  type  object
my_list = [12, 45, 65, 65, 87, 98, 65]

my_set = set(my_list)

print(my_set)
print(type(my_set))
#create  a  blank set  .check  the  type  of the  object  using  the  type()  function

# Create a blank set
my_set = set()

# Check the type of object
print(type(my_set))
# Create a set
companies = {"Google", "Microsoft", "Apple", "Amazon", "Facebook"}

# Count the number of elements
print(len(companies))
# Create a set
numbers = {12, 45, 65, 87, 98, 32}

# Get the maximum value
print(max(numbers))
companies = {"Google", "Microsoft", "Amazon"}

companies.add("Apple")

print(companies)

companies = {"Google", "Microsoft", "Amazon"}

companies.discard("Google")

print(companies)

companies = {"Google", "Microsoft", "Amazon"}

companies.remove("Microsoft")

print(companies)