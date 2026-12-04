test_input = ''
fileName = 'input.txt'
fileName = 'test-input.txt'
areal = []

with open(fileName) as f:
	test_input = f.read()

	for line in test_input.splitlines():
		if 0 <= 1 < len(line):
			areal.append(line)
		f.close()

# print(areal)
# PART ONE
def part_one():
	square_count = 0

	for a, line in enumerate(areal):
		indices = [i for i, x in enumerate(line) if x == '#']
		# print(f'scan line {a}')
		for i in indices: 
			# print(f'scan indice {i}')
			current_pos = i
			current_level = a
			distances = [i - current_pos for i, x in enumerate(line) if x == '#' and i > current_pos]
			# print('distances of current line', distances)
			for distance in distances:
				if current_level + distance <= len(areal) - 1:
					current_line = areal[current_level + distance]
					vertical_occurence = current_line[current_pos]

					if vertical_occurence == '#':
						# print(f'found square bottom left corner in line:{current_level + distance} {current_line} index: {current_pos}')

						# print(current_line[distance], distance, current_pos)
						if current_line[current_pos + distance] == '#':
							# print(f'found square bottom right corner in line: {distance} {areal[distance]} index: {distance}')
							# print('complete square')
							square_count +=1
			
	print(f"Part One - Total Squares of {square_count}.")

#PART TWO
def part_two():
	
	print("Part Two - Total Steps")

part_one()
# part_two()