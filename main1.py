name="penguin"
age=15
is_student=True
weight=38.5
print("\nBefore Type Casting.....")
print(age,"age type is:", type (age))
print(name,"name type is:", type (name))
print(is_student,"is_student type is:", type (is_student))
print("\nAfter Type Casting.....")
age=str(age)
print(age)
print(age,"age data type is:", type (age))
weight=int(weight)
print(weight)
print(weight,"weight data type is:", type (weight))
