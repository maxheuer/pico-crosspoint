import sys
import serial

class ArraySerial:
    def __init__(self, path, vals=[0]*16):
        self.port = serial.Serial(path)
        self.data = vals
        self.update()
    
    def set_vals(self, vals):
        self.data = vals
    def get_vals(self):
        return self.data

    def update(self):
        self.port.write(bytearray([((self.data[i] >> (8 * j)) & 0xFF) for i in range(16) for j in range(2)]))

    def connect(self, x, y):
        self.data[y] |= (1 << x)

    def disconnect(self, x, y):
        self.data[y] &= ~(1 << x)

def print_grid(array_serial):
    vals = array_serial.get_vals()
    print("|y\\x|" + "|".join(f" {x+1:>2}" for x in range(16)) + "|")
    print("|---|" + "---|" * 16)
    for y in range(16):
        row = f"| {y+1:>2}|"
        for x in range(16):
            if vals[y] & (1 << x):
                row += " X |"
            else:
                row += "   |"
        print(row)

def parse_pairs(split):
    ret = []
    for pair in split:
        p = pair.split(",")
        ret.append((int(p[0]), int(p[1])))
    return ret

# comport = '/dev/ttyACM0'
comport = '/dev/tty.usbmodem1201'

array_serial = ArraySerial(comport, [0] * 16)
# array_serial = ArraySerial(comport, [(1 << i) for i in range(16)])

while True:
    try:
        cinput = input("cmd: ").strip().split()
        cmd = cinput[0].upper()
        
        if cmd == "R":
            array_serial.set_vals([0] * 16)
            print("Disconnected all switches.")
        
        elif cmd == "C":
            for y, x in parse_pairs(cinput[1:]):
                if 1 <= y <= 16 and 1 <= x <= 16:
                    array_serial.connect(x-1, y-1)
                else:
                    print(f"Invalid coordinates: {y}, {x}.")
            array_serial.update()
        
        elif cmd == "D":
            for y, x in parse_pairs(cinput[1:]):
                if 1 <= y <= 16 and 1 <= x <= 16:
                    array_serial.disconnect(x-1, y-1)
                else:
                    print(f"Invalid coordinates: {y}, {x}.")
            array_serial.update()
        
        elif cmd == "Q":
            print("Exiting.")
            break

        elif cmd == "V":
            if array_serial.port.in_waiting > 0:
                data = array_serial.port.read(array_serial.port.in_waiting)
                try:
                    # Decode the raw bytes to UTF-8
                    utf8_data = data.decode('utf-8')
                    print(utf8_data, end='')  # Print raw UTF-8 data
                except UnicodeDecodeError:
                    # Handle decoding errors gracefully
                    print(data.decode('utf-8', errors='replace'), end='')
            

        elif cmd == "P":
            print_grid(array_serial)
        
        else:
            print("Unknown command.")
    
    except KeyboardInterrupt:
        print("\nExiting.")
        break
