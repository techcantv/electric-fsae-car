/* STM32G473VE: 512 KB flash, 96 KB RAM (SRAM1 + SRAM2). CCM is not used. */
ENTRY(Reset_Handler)
_estack = ORIGIN(RAM) + LENGTH(RAM);
MEMORY
{
  FLASH (rx) : ORIGIN = 0x08000000, LENGTH = 512K
  RAM (rwx)  : ORIGIN = 0x20000000, LENGTH = 96K
}
SECTIONS
{
  .isr_vector : { KEEP(*(.isr_vector)) . = ALIGN(8); } > FLASH
  .text : { *(.text*) *(.glue_7*) KEEP(*(.init)) KEEP(*(.fini)) *(.rodata*) . = ALIGN(8); _etext = .; } > FLASH
  .ARM.extab : { *(.ARM.extab*) } > FLASH
  .ARM : { __exidx_start = .; *(.ARM.exidx*) __exidx_end = .; } > FLASH
  .init_array : { __preinit_array_start = .; KEEP(*(.preinit_array*)) __preinit_array_end = .; __init_array_start = .; KEEP(*(SORT(.init_array.*))) KEEP(*(.init_array*)) __init_array_end = .;
                  __fini_array_start = .; KEEP(*(.fini_array*)) __fini_array_end = .; } > FLASH
  .data : { _sdata = .; *(.data*) . = ALIGN(8); _edata = .; } > RAM AT > FLASH
  _sidata = LOADADDR(.data);
  .bss (NOLOAD) : { _sbss = .; __bss_start__ = .; *(.bss*) *(COMMON) . = ALIGN(8); _ebss = .; __bss_end__ = .; end = .; _end = .; } > RAM
  ASSERT(_ebss + 0x2000 <= _estack, "less than 8 KB left for the stack")
}
