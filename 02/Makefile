TARGET := 2
SRCS := 2.swift

.PHONY: all clean

all: $(TARGET)

$(TARGET): $(SRCS)
	swiftc $(SRCS) -o $(TARGET) $(LDFLAGS)

clean:
	-rm $(TARGET)
