/* USB console: one CDC serial port (TinyUSB). Only for the bench; the car runs without it. */
#include "tusb.h"
#include "hw.h"

static const tusb_desc_device_t device = {
    .bLength = sizeof(tusb_desc_device_t), .bDescriptorType = TUSB_DESC_DEVICE, .bcdUSB = 0x0200, .bDeviceClass = TUSB_CLASS_MISC,
    .bDeviceSubClass = MISC_SUBCLASS_COMMON, .bDeviceProtocol = MISC_PROTOCOL_IAD, .bMaxPacketSize0 = CFG_TUD_ENDPOINT0_SIZE,
    .idVendor = 0xCAFE, .idProduct = 0x4010,             /* TinyUSB's example numbers: for own use only, not for sale */
    .bcdDevice = 0x0100, .iManufacturer = 1, .iProduct = 2, .iSerialNumber = 0, .bNumConfigurations = 1 };
enum { LEN = TUD_CONFIG_DESC_LEN + TUD_CDC_DESC_LEN };
static const uint8_t config[] = { TUD_CONFIG_DESCRIPTOR(1, 2, 0, LEN, 0, 100), TUD_CDC_DESCRIPTOR(0, 0, 0x81, 8, 0x02, 0x82, 64) };
static const char *const text[] = { 0, "FSAE EV", "Vehicle controller" };

const uint8_t *tud_descriptor_device_cb(void) { return (const uint8_t *)&device; }
const uint8_t *tud_descriptor_configuration_cb(uint8_t i) { (void)i; return config; }
const uint16_t *tud_descriptor_string_cb(uint8_t i, uint16_t lang)
{
    static uint16_t d[32];
    int n = 0;
    (void)lang;
    if (i == 0) { d[1] = 0x0409; n = 1; }
    else if (i < sizeof text / sizeof *text) { for (const char *s = text[i]; s[n] && n < 31; n++) d[1 + n] = (uint8_t)s[n]; }
    else return 0;
    d[0] = (uint16_t)(TUSB_DESC_STRING << 8 | (2 * n + 2));
    return d;
}
void USB_LP_IRQHandler(void) { tud_int_handler(0); }
void USB_HP_IRQHandler(void) { tud_int_handler(0); }

void usb_init(void)
{
    RCC->APB1ENR1 |= RCC_APB1ENR1_USBEN;
    (void)RCC->APB1ENR1;
    NVIC_SetPriority(USB_LP_IRQn, 6);
    NVIC_SetPriority(USB_HP_IRQn, 6);
    tud_init(0);
}
void usb_task(void) { tud_task(); }
int usb_get(void) { return tud_cdc_available() ? tud_cdc_read_char() : -1; }
void usb_put(const char *s)
{
    if (!tud_cdc_connected()) return;
    for (; *s; s++) if (!tud_cdc_write_char(*s)) break;  /* full: dropped, nothing waits */
    tud_cdc_write_flush();
}
