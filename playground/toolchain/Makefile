CC = gcc
CFLAGS = -std=c11 -Wall -Wextra -g -O0

.PHONY: all run clean

all: demo

demo: hello.c
	$(CC) $(CFLAGS) hello.c -o demo

run: demo
	./demo

clean:
	rm -f demo