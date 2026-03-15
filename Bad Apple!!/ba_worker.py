import bit

def set_tile(which):
	if get_ground_type() == which:
		sleep(200)
	else:
		till()

def sleep(amount=3):
	for i in range(amount-3):
		pass

def work(data):
	sleep((max_drones()-num_drones())*400+200-5)
	worker(data)

def worker(data):
	y = get_pos_y()
	idx = 31-y
	line = data[idx]
	for j in range(32):
		tile = Grounds.Grassland
		if bit.bitwise_and(line, 1) == 1:
			tile = Grounds.Soil
		line = bit.shift_right(line, 1)
		set_tile(tile)
		move(East)
def draw_frame(frame):
	for j in range(31):
		def wrap():
			work(frame)
		spawn_drone(wrap)
		move(North)
	worker(frame)
	move(North)