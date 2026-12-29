/* Log on the microSD card (FAT32, SPI): LOGnnnn.CSV, one line each 10 ms, written from the main loop. A missing or broken card changes nothing else. */
#include "sdlog.h"
#include "ff.h"
#include "diskio.h"
#include "hw.h"
#include <stdio.h>
#include <string.h>

static bool block_card, ready_card;
static uint8_t idle(uint32_t ms) { uint32_t t0 = hw_ms(); uint8_t r; do r = hw_spi(0xFF); while (r != 0xFF && hw_ms() - t0 < ms); return r; }
static void release(void) { pin_set(SD_CS, true); hw_spi(0xFF); }

static uint8_t command(uint8_t cmd, uint32_t arg)
{
    if (cmd & 0x80) { cmd &= 0x7F; uint8_t r = command(55, 0); if (r > 1) return r; }
    release();
    pin_set(SD_CS, false);
    if (cmd != 0 && idle(500) != 0xFF) return 0xFF;
    hw_spi(0x40 | cmd); hw_spi((uint8_t)(arg >> 24)); hw_spi((uint8_t)(arg >> 16)); hw_spi((uint8_t)(arg >> 8)); hw_spi((uint8_t)arg);
    hw_spi(cmd == 0 ? 0x95 : cmd == 8 ? 0x87 : 0x01);
    uint8_t r = 0xFF;
    for (int k = 0; k < 10 && r & 0x80; k++) r = hw_spi(0xFF);
    return r;
}

DSTATUS disk_status(BYTE d) { return d == 0 && ready_card ? 0 : STA_NOINIT; }
DSTATUS disk_initialize(BYTE d)
{
    if (d) return STA_NOINIT;
    ready_card = false;
    hw_spi_fast(false);
    pin_set(SD_CS, true);
    for (int k = 0; k < 12; k++) hw_spi(0xFF);
    if (command(0, 0) == 1 && command(8, 0x1AA) == 1) {
        uint8_t r[4];
        for (int k = 0; k < 4; k++) r[k] = hw_spi(0xFF);
        uint32_t t0 = hw_ms();
        while (r[3] == 0xAA && hw_ms() - t0 < 1000) if (command(0x80 | 41, 1u << 30) == 0) {
            if (command(58, 0) == 0) { for (int k = 0; k < 4; k++) r[k] = hw_spi(0xFF); block_card = r[0] & 0x40; ready_card = true; }
            break;
        }
    }
    release();
    hw_spi_fast(ready_card);
    return disk_status(0);
}
DRESULT disk_read(BYTE d, BYTE *buf, LBA_t at, UINT n)
{
    if (d || !ready_card) return RES_NOTRDY;
    for (; n; n--, at++, buf += 512) {
        if (command(17, block_card ? at : at * 512) != 0) break;
        uint32_t t0 = hw_ms(); uint8_t t;
        do t = hw_spi(0xFF); while (t == 0xFF && hw_ms() - t0 < 200);
        if (t != 0xFE) break;
        for (int k = 0; k < 512; k++) buf[k] = hw_spi(0xFF);
        hw_spi(0xFF); hw_spi(0xFF);
    }
    release();
    return n ? RES_ERROR : RES_OK;
}
DRESULT disk_write(BYTE d, const BYTE *buf, LBA_t at, UINT n)
{
    if (d || !ready_card) return RES_NOTRDY;
    for (; n; n--, at++, buf += 512) {
        if (command(24, block_card ? at : at * 512) != 0) break;
        hw_spi(0xFF); hw_spi(0xFE);
        for (int k = 0; k < 512; k++) hw_spi(buf[k]);
        hw_spi(0xFF); hw_spi(0xFF);
        if ((hw_spi(0xFF) & 0x1F) != 5 || idle(500) != 0xFF) break;
    }
    release();
    return n ? RES_ERROR : RES_OK;
}
DRESULT disk_ioctl(BYTE d, BYTE c, void *p)
{
    (void)p;
    if (d || !ready_card || c != CTRL_SYNC) return RES_PARERR;
    pin_set(SD_CS, false); uint8_t r = idle(500); release();
    return r == 0xFF ? RES_OK : RES_ERROR;
}

static FATFS fs;
static FIL file;
static bool open;
static char line[1024];
static UINT used;
static uint32_t synced, tried;

static bool start(void)
{
    char name[16];
    if (f_mount(&fs, "", 1) != FR_OK) return false;
    for (int k = 1; k < 10000; k++) {
        snprintf(name, sizeof name, "LOG%04d.CSV", k);
        FRESULT r = f_open(&file, name, FA_CREATE_NEW | FA_WRITE);
        if (r == FR_OK) return true;
        if (r != FR_EXIST) return false;
    }
    return false;
}
bool sdlog_running(void) { return open; }
void sdlog_task(const char *header)
{
    bool card = !pin_get(SD_DET);                        /* switch closes with a card in */
    if (open && !card) { f_unmount(""); open = ready_card = false; }
    if (!open && card && hw_ms() - tried > 3000) {
        tried = hw_ms();
        open = start();
        used = 0;
        if (open) sdlog_line(header);
    }
    if (open && hw_ms() - synced > 1000) { synced = hw_ms(); if (f_sync(&file) != FR_OK) open = false; }     /* power may go at any time: at most 1 s is lost */
}
void sdlog_line(const char *s)
{
    if (!open) return;
    UINT n = (UINT)strlen(s), done;
    if (used + n > sizeof line) { if (f_write(&file, line, used, &done) != FR_OK || done != used) open = false; used = 0; }
    if (n <= sizeof line) { memcpy(line + used, s, n); used += n; }
}
