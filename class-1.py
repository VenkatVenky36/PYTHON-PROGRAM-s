'''char_a = "A"
char_b = 'R'
ascii_value_a = ord(char_a)
ascii_value_b = ord(char_b)
print("print a is",ascii_value_a)
print("print b is",ascii_value_b)

ascii_value = 65
charct = chr(ascii_value)
print(charct)


a = 10
a = float(a)
print("int to print",type(a))
print("int to float",a)'''

adj = ["red", "big", "tasty"]
fruits = ["apple", "banana", "cherry"]
item = [1, 2, 3]

for x in adj:
	for y in fruits:
		for z in item:
			print(x, y,z)
