TARGET := 4
SRCS := 4.swift

.PHONY: all clean

all: $(TARGET)

$(TARGET): $(SRCS)
	swiftc $(SRCS) -o $(TARGET) $(LDFLAGS)

clean:
	-rm $(TARGET)
