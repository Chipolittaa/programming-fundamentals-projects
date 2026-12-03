CC = gcc
CFLAGS = -std=c11 -Wall -Wextra -Werror
TARGET = bit_reverse

.PHONY: all clean

all: $(TARGET)

$(TARGET): main.c
	$(CC) $(CFLAGS) -o $(TARGET) main.c

clean:
	rm -f $(TARGET)
