import serial
import time

def write_data(serial_port, data):
    flat_data = bytearray()
    for num in data:
        flat_data.extend(num.to_bytes(2, byteorder='little'))
    serial_port.write(flat_data)

def read_data(serial_port):
    """Read data from the serial port and print it as UTF-8."""
    if serial_port.in_waiting > 0:
        data = serial_port.read(serial_port.in_waiting)
        try:
            # Decode the raw bytes to UTF-8
            utf8_data = data.decode('utf-8')
            print(utf8_data, end='')  # Print raw UTF-8 data
        except UnicodeDecodeError:
            # Handle decoding errors gracefully
            print(data.decode('utf-8', errors='replace'), end='')

def rotate_first_entry(arr):
    """Shift the first entry in the array left by one bit."""
    arr[0] = (arr[0] << 1) & 0xFFFF  # Keep it within 16 bits
    return arr

if __name__ == "__main__":
    # Initialize 16-element array of 16-bit unsigned integers (first entry is 1, rest are zeroes)
    # data = [0] + [2] + [0] * 14
    # 9, 11, 14, 8, 5, 1
    data = [1 << i for i in range(0,16)]
    data = [0] * 16

    # Open serial port (update with correct port for your system)
    # /dev/ttyACM0
    comport = "/dev/tty.usbmodem1201"
    with serial.Serial(comport, baudrate=115200, timeout=None, parity=serial.PARITY_NONE, stopbits=serial.STOPBITS_ONE, bytesize=serial.EIGHTBITS) as ser:  # Update port for Linux or COM1 for Windows
        # write_data(ser, [0] * 16)
        while True:
            # Write the inverted and shifted data to the serial port
            write_data(ser, data)

            time.sleep(.0005) # sleep to wait for the device to update...

            # Print any incoming data from the serial port as UTF-8
            read_data(ser)
            
            # Shift the first entry left every 2 seconds
            # data = rotate_first_entry(data)
            
            # Wait for 2 seconds before the next shift
            data = [0] * 16
            time.sleep(.006)
            val = input("what?").split(" ")
            x = int(val[0])
            y = int(val[1])
            data[y] |= (1 << x)

