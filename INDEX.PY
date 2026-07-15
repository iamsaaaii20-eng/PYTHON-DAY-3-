# my_dict = {
#     "name" : "john" ,
#     "age"  : "18" ,
#     "city" : "calicut"

# }
# print(my_dict)

# # create dict 
# my_dict = {"name" : 'john' , 'age' : 30 , 'city' : 'newyork' }
# empty_dict = {}

# my_dict = {
#     "name" : "sai" ,
#     "age"  : "18" ,
#     "city" : "calicut" , 
#     # "name" : "sai"

# }
# print(my_dict['name'])
# print(my_dict['age'])
# print(my_dict['city'])

# ====================================
# methods


# my_dict = {
#     "name" : "john" ,
#     "age"  : "18" ,
#     "city" : "calicut" , 
#     "is_active" : True ,


# }
# print(my_dict.keys())
# print(type(my_dict.keys()))


# # value 
# print(my_dict.values())


# # item 
# print(my_dict.items())


# get(key, default) - Safely get value
# print(my_dict.get("rolnum ", 0))


# pop(key) - Remove and return value 

# my_dict = {
#     "name" : "john" ,
#     "age"  : "18" ,
#     "city" : "calicut" , 
#     "is_active" : True ,
# }

# print( my_dict.pop ("city"))
# print(my_dict)


# # update(dict2) - Merge dictionaries
# dict1 = {'a' : 1 , 'b' : 2}
# dict2 = {'c' : 3 , 'd' : 4}

# dict1.update(dict2)
# print(dict1)


# # clear() - Remove all items
# dict1.clear()
# print(dict1)

# copy() - Create shallow copy
dict2 = { 'c' : 3 , 'd' : 4}

new_dict = dict2.copy()
print(new_dict)