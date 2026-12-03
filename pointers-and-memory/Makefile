CC = gcc
CFLAGS = -std=c11 -Wall -Wextra -Werror -O2
TARGET = matrix_transform

.PHONY: all clean

all: $(TARGET)

$(TARGET): main.c
	$(CC) $(CFLAGS) -o $(TARGET) main.c

clean:
	rm -f $(TARGET)
