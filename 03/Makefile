TARGET := 3
SRCS := 3.swift

.PHONY: all clean

all: $(TARGET)

$(TARGET): $(SRCS)
	swiftc $(SRCS) -o $(TARGET) $(LDFLAGS)

clean:
	-rm $(TARGET)
