#ifndef SDLOG_H
#define SDLOG_H
#include <stdbool.h>
void sdlog_task(const char *header);
void sdlog_line(const char *s);
bool sdlog_running(void);
#endif
