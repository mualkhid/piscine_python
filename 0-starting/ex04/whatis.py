import sys

try:
	argv = sys.argv
	assert len(argv) == 2, "more than one argument is provided"
	assert argv[1].lstrip('-').isdigit(), "argument is not an integer"
	num = int(argv[1])
	if num % 2 == 0:
		print("I'm Even.")
	else:
		print("I'm Odd.")
except AssertionError as e:
	print(f"AssertionError: {e}")