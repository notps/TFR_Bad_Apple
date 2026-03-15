import f1
import f2
import f3
import f4
import f5
import f6
import f7
import ba_parser
import ba_worker

seg = [
	ba_parser.parse_data(f1.data),
	ba_parser.parse_data(f2.data),
	ba_parser.parse_data(f3.data),
	ba_parser.parse_data(f4.data),
	ba_parser.parse_data(f5.data),
	ba_parser.parse_data(f6.data),
	ba_parser.parse_data(f7.data)
]
data = []

clear()

frame = 0

for i in range(6573):
	frame = i%1000
	data = seg[i//1000]
	ba_worker.draw_frame(data[frame])
quick_print("Bad apple!")
quick_print(get_tick_count(), "ticks elapsed.")