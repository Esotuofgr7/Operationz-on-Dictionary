my_dict = {}

my_dict = {1: 'Grapes', 2: 'Ruler'}

my_dict = {'name': 'Sean', 1: [2, 4, 3]}
my_dict = {'name': 'Jerry', 'age': 26}

print(my_dict['name'])
print(my_dict.get('age'))

my_dict = {'name': 'Jack', 'age': 47}

print(my_dict['name'])
print(my_dict.get('age'))

my_dict['age'] = 27
print(my_dict)

print("Address :", my_dict.get('address'))

my_dict.clear
print(my_dict)
