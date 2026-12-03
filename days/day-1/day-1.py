testInput = ''
fileName = 'input.txt'
# fileName = 'test-input.txt'
result = 1

with open(fileName) as f:
	testInput = f.read()
	f.close()

ids = testInput.splitlines()
id_dict = {i:ids.count(i) for i in ids}

sorted_dict = {}
for key in sorted(id_dict, key=id_dict.get):
    sorted_dict[key] = id_dict[key]

print(sorted_dict)
for x in list(sorted_dict)[0:3]:
	print(x)
	result = result * int(x)

print(result)

