import ba_data
import ba_worker

data = ba_data.data

clear()

frame = 0

for i in range(len(data)):
	frame = data[i]
	ba_worker.draw_frame(frame)
quick_print("Bad apple!")
quick_print(get_tick_count(), "ticks elapsed.")