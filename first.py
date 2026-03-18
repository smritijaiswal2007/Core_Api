import json
# p_data={'x':10,'y':20,'z':30}
# J_data=json.dumps(p_data)
# print(J_data)
# print(type(J_data))
# set and frozen set datatype cannot be convert in json
# list , tupple and other data type can be convert in json
# unordered collection cannot be convert into json to python or python to json
# # p_data = 10
# # p_data = "python"
# # p_data = [1,2,4,5,3]
# p_data = (2,3,4,5)
# # p_data = {1,2,3,4,5,6}
# print(json.dumps(p_data))
# J_data=[1,2,"java"]
# print(type(J_data))
J_data='{"x":true,"y":false,"z":null}'
print(type(J_data))
p_data=json.loads(J_data)
print(p_data)
print(type(p_data))


