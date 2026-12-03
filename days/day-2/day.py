test_input = ''
fileName = 'input.txt'
# fileName = 'test-input.txt'
waypoint_pattern = 'roygbv'

with open(fileName) as f:
	test_input = f.read()
	f.close()

# PART ONE
def part_one():
	i = 0
	total_steps = 0

	for instruction in test_input:
		steps = 1
		while True:
			if (i < len(waypoint_pattern) - 1):
				i += 1
			else: 
				i = 0

			if instruction == waypoint_pattern[i]:
				total_steps += steps
				break
			else: 
				steps += 1
	print("Part One - Total Steps", total_steps)

#PART TWO
def part_two():
	i = 0
	total_steps = 0

	remaining_instructions = list(test_input.strip())
	while remaining_instructions:
		instruction = max(
			remaining_instructions,
			key=lambda color: (
				(waypoint_pattern.index(color) - i) % len(waypoint_pattern)
				or len(waypoint_pattern)
			),
		)

		steps_to_colour = (waypoint_pattern.index(instruction) - i) % len(waypoint_pattern)
		steps = steps_to_colour or len(waypoint_pattern)
		i = waypoint_pattern.index(instruction)
		remaining_instructions.remove(instruction)
		total_steps += steps
	print("Part Two - Total Steps", total_steps)

part_one()
part_two()