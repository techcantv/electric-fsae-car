/* Stand-in for the chip's header, only for test_main.c on the PC. */
#ifndef MOCK_STM32
#define MOCK_STM32
#include <stdint.h>
typedef struct { volatile uint32_t IDR, BSRR; } GPIO_TypeDef;
extern GPIO_TypeDef mock_port[5];
#define GPIOA (&mock_port[0])
#define GPIOB (&mock_port[1])
#define GPIOC (&mock_port[2])
#define GPIOD (&mock_port[3])
#define GPIOE (&mock_port[4])
typedef struct { uint32_t CYCCNT; } mock_dwt_t;
typedef struct { uint32_t LOAD, VAL, CTRL; } mock_tick_t;
extern mock_dwt_t mock_dwt;
extern mock_tick_t mock_tick;
#define DWT (&mock_dwt)
#define SysTick (&mock_tick)
#define SysTick_IRQn 0
#define SysTick_CTRL_CLKSOURCE_Msk 4
#define SysTick_CTRL_TICKINT_Msk 2
#define SysTick_CTRL_ENABLE_Msk 1
static inline void NVIC_SetPriority(int i, int p) { (void)i; (void)p; }
static inline void __disable_irq(void) { }
static inline void __enable_irq(void) { }
#endif
