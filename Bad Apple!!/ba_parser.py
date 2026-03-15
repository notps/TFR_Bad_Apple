import bit

# 2025 Oct 17
# as far as I know theres no string operations
# or converting function in this game (yet)
def get_hex(ch):
	if ch == "0":
		return 0
	elif ch == "1":
		return 1
	elif ch == "2":
		return 2
	elif ch == "3":
		return 3
	elif ch == "4":
		return 4
	elif ch == "5":
		return 5
	elif ch == "6":
		return 6
	elif ch == "7":
		return 7
	elif ch == "8":
		return 8
	elif ch == "9":
		return 9
	elif ch == "a":
		return 10
	elif ch == "b":
		return 11
	elif ch == "c":
		return 12
	elif ch == "d":
		return 13
	elif ch == "e":
		return 14
	elif ch == "f":
		return 15

A = "00000000"
B = "ffffffff"
C = "0007e000"
D = "ffff0000"
E = "0007c000"
F = "0003c000"
G = "000ff000"
H = "000007ff"
I = "0003e000"
J = "000fe000"
K = "0000ffff"
L = "00038000"
M = "00078000"
N = "000fc000"
O = "0007f000"
P = "0001c000"
Q = "0001e000"
R = "00f80000"
S = "fff8e000"
T = "0003f000"
U = "fff01fff"
V = "000003ff"
W = "003ff000"
X = "ffc01fff"
Y = "ffe01fff"
Z = "00018000"
y = "ff"
z = "00"
def each_line(input):
	result = []
	i = 0
	while i < len(input):
		value = 0
		for _ in range(8):
			value = bit.shift_left(value, 4)
			value += get_hex(input[i])
			i += 1
		result.append(value)
	return result

def parse_string(input):
	result = []
	for ch in input:
		if ch == "A":
			for ch2 in parse_string(A):
				result.append(ch2)
		elif ch == "B":
			for ch2 in parse_string(B):
				result.append(ch2)
		elif ch == "C":
			for ch2 in parse_string(C):
				result.append(ch2)
		elif ch == "D":
			for ch2 in parse_string(D):
				result.append(ch2)
		elif ch == "E":
			for ch2 in parse_string(E):
				result.append(ch2)
		elif ch == "F":
			for ch2 in parse_string(F):
				result.append(ch2)
		elif ch == "G":
			for ch2 in parse_string(G):
				result.append(ch2)
		elif ch == "H":
			for ch2 in parse_string(H):
				result.append(ch2)
		elif ch == "I":
			for ch2 in parse_string(I):
				result.append(ch2)
		elif ch == "J":
			for ch2 in parse_string(J):
				result.append(ch2)
		elif ch == "K":
			for ch2 in parse_string(K):
				result.append(ch2)
		elif ch == "L":
			for ch2 in parse_string(L):
				result.append(ch2)
		elif ch == "M":
			for ch2 in parse_string(M):
				result.append(ch2)
		elif ch == "N":
			for ch2 in parse_string(N):
				result.append(ch2)
		elif ch == "O":
			for ch2 in parse_string(O):
				result.append(ch2)
		elif ch == "P":
			for ch2 in parse_string(P):
				result.append(ch2)
		elif ch == "Q":
			for ch2 in parse_string(Q):
				result.append(ch2)
		elif ch == "R":
			for ch2 in parse_string(R):
				result.append(ch2)
		elif ch == "S":
			for ch2 in parse_string(S):
				result.append(ch2)
		elif ch == "T":
			for ch2 in parse_string(T):
				result.append(ch2)
		elif ch == "U":
			for ch2 in parse_string(U):
				result.append(ch2)
		elif ch == "V":
			for ch2 in parse_string(V):
				result.append(ch2)
		elif ch == "W":
			for ch2 in parse_string(W):
				result.append(ch2)
		elif ch == "X":
			for ch2 in parse_string(X):
				result.append(ch2)
		elif ch == "Y":
			for ch2 in parse_string(Y):
				result.append(ch2)
		elif ch == "Z":
			for ch2 in parse_string(Z):
				result.append(ch2)
		elif ch == "y":
			for ch2 in parse_string(y):
				result.append(ch2)
		elif ch == "z":
			for ch2 in parse_string(z):
				result.append(ch2)
		else:
			result.append(ch)
	return result

def parse_data(input):
	result = []
	for v in input:
		result.append(each_line(parse_string(v)))
	return result