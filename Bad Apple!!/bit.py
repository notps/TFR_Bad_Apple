# used a for loop to ensure every call takes
# the equal amount of ticks to compute
# in order to sync all the drones
# but now that i respawn them each frame
# it is no longer needed, but im lazy :)
def bitwise_and(a, b, bit_width=32):
	result = 0
	bit = 1
	for _ in range(bit_width):
		a_bit = a % 2
		b_bit = b % 2
		if a_bit and b_bit:
			result += bit
		a //= 2
		b //= 2
		bit *= 2
	return result

def shift_right(n, k):
	return n // (2 ** k)

def shift_left(n, k):
	return n * (2 ** k)