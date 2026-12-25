CC := gcc
CFLAGS := -Wall -Wextra -std=c11 -O2

.PHONY: all test clean

all: test_caesar

test_caesar: caesar.c test_caesar.c caesar.h
	$(CC) $(CFLAGS) caesar.c test_caesar.c -o test_caesar

test: test_caesar
	./test_caesar

clean:
	rm -f test_caesar
