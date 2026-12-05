TARGET := 5
SRCS := 5.swift

.PHONY: all clean

all: $(TARGET)

$(TARGET): $(SRCS)
	swiftc -O $(SRCS) -o $(TARGET) $(LDFLAGS)

clean:
	-rm $(TARGET)
