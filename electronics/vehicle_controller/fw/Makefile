# make            build/vehicle_controller.elf .bin .hex
# make test       the rule logic on this PC, one test per rule clause
# make mutants    do the tests notice planted mistakes?
# make flash      over USB: hold BOOT, press RESET, then this (dfu-util)
CROSS ?= $(firstword $(wildcard $(HOME)/.local/opt/arm-gnu-toolchain-*/bin/arm-none-eabi-gcc) $(wildcard $(HOME)/.platformio/packages/toolchain-gccarmnoneeabi/bin/arm-none-eabi-gcc) arm-none-eabi-gcc)
CC = $(CROSS)
OBJCOPY = $(CC:gcc=objcopy)
SIZE = $(CC:gcc=size)
B = build
TU = third_party/tinyusb/src
SRC = src/main.c src/vcu_logic.c src/can_proto.c src/hw.c src/usb.c src/sdlog.c src/startup_stm32g473xx.s
LIBS = third_party/fatfs/ff.c $(TU)/tusb.c $(TU)/common/tusb_fifo.c $(TU)/device/usbd.c $(TU)/device/usbd_control.c $(TU)/class/cdc/cdc_device.c $(TU)/portable/st/stm32_fsdev/dcd_stm32_fsdev.c
OBJ = $(patsubst %,$(B)/%.o,$(SRC) $(LIBS))
CPU = -mcpu=cortex-m4 -mthumb -mfpu=fpv4-sp-d16 -mfloat-abi=hard
DEF = -DSTM32G473xx $(DEFINES)
INC = -Isrc -isystem third_party/cmsis_core -isystem third_party/cmsis_device_g4/Include -isystem third_party/fatfs -isystem $(TU)
CFLAGS = $(CPU) $(DEF) $(INC) -std=gnu11 -O2 -g -ffunction-sections -fdata-sections -ffile-prefix-map=$(CURDIR)=.
WARN = -Wall -Wextra -Wshadow -Wdouble-promotion -Werror
LDFLAGS = $(CPU) -T src/stm32g473.ld -nostartfiles --specs=nano.specs --specs=nosys.specs -Wl,--gc-sections -Wl,-Map=$(B)/vehicle_controller.map -Wl,--no-warn-rwx-segments

all: $(B)/vehicle_controller.bin $(B)/vehicle_controller.hex
$(B)/vehicle_controller.elf: $(OBJ) src/stm32g473.ld
	$(CC) $(OBJ) $(LDFLAGS) -lm -o $@
	$(SIZE) $@
%.bin: %.elf
	$(OBJCOPY) -O binary $< $@
%.hex: %.elf
	$(OBJCOPY) -O ihex $< $@
$(B)/src/%.c.o: src/%.c $(wildcard src/*.h) Makefile
	@mkdir -p $(@D)
	$(CC) $(CFLAGS) $(WARN) -c $< -o $@
$(B)/%.o: %
	@mkdir -p $(@D)
	$(CC) $(CFLAGS) -w -c $< -o $@

HOSTCC ?= gcc
test: $(B)/test_logic $(B)/test_main
	./$(B)/test_main
	./$(B)/test_logic
	python3 test/check_pins.py
$(B)/test_logic: test/test_logic.c src/vcu_logic.c src/can_proto.c $(wildcard src/*.h)
	@mkdir -p $(B)
	$(HOSTCC) -std=c11 -Wall -Wextra -Werror -g -fsanitize=address,undefined -o $@ test/test_logic.c src/vcu_logic.c src/can_proto.c -lm
$(B)/test_main: test/test_main.c src/main.c src/vcu_logic.c src/can_proto.c $(wildcard src/*.h) test/mock/stm32g4xx.h
	@mkdir -p $(B)
	$(HOSTCC) -std=gnu11 -Wall -Wextra -Itest/mock -Isrc -g -fsanitize=address,undefined -o $@ test/test_main.c src/vcu_logic.c src/can_proto.c -lm
mutants:
	python3 test/mutate.py
flash: $(B)/vehicle_controller.bin
	dfu-util -a 0 -d 0483:df11 -s 0x08000000:leave -D $<
clean:
	rm -rf $(B)
.PHONY: all test mutants flash clean
