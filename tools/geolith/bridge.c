/* Headless M200 test frontend. One emulator instance per Python process. */
#include <stdint.h>
#include <stdio.h>
#include <stdarg.h>
#include <string.h>
#include "geo.h"
#include "geo_lspc.h"
#include "geo_m68k.h"
#include "geo_mixer.h"
#include "geo_neo.h"
#include "geo_rtc.h"

static uint32_t pixels[320 * 264];
static int16_t pcm[65536];
static unsigned keys, system_keys, region;
static int faults, words;

static int rtc(int64_t *seconds) {
    *seconds = 1767225600; /* 2026-01-01 UTC */
    return 1;
}

static void message(int level, const char *format, ...) {
    /* Include unmapped bus accesses, even when logged at debug level. */
    if (level != GEO_LOG_ERR && !strstr(format, "Unknown") && !strstr(format, "invalid"))
        return;
    ++faults;
    va_list args;
    va_start(args, format);
    vfprintf(stderr, format, args);
    va_end(args);
}

/* Active-low P1, coin and start. Tests can replace the system callbacks. */
static unsigned pad(unsigned port) { return port ? 255 : (keys ^ 255) & 255; }
static unsigned coin(void) { return 7 ^ ((system_keys >> 1) & 1); }
static unsigned start(void) { return 63 ^ (system_keys & 1); }
static unsigned cabinet(void) { return 0xc0; }
static unsigned switches(void) { return 255; }
static void audio(size_t n) { words = (int)n; }

/* Names retained for ctypes compatibility with the archived scenarios. */
void set_region25(unsigned value) { region = value; }
int errors25(void) { return faults; }
int count25(void) { return words; }
const int16_t *audio25(void) { return pcm; }
const void *workram(void) { return geo_m68k_ram_ptr(); }
const void *vram(void) { return geo_lspc_vram_ptr(); }
void board(unsigned value) { geo_m68k_board_set(value); }

int boot(void *rom, size_t size, void *bios, size_t length, int mvs) {
    geo_rtc_set_callback(rtc);
    geo_log_set_callback(message);
    geo_set_system(mvs);
    geo_set_region(region);
    geo_set_div68k(1);
    geo_lspc_set_buffer(pixels);
    geo_lspc_set_palette(0);
    geo_lspc_set_sprlimit(96);
    geo_mixer_set_buffer(pcm);
    geo_mixer_set_callback(audio);
    geo_mixer_init();
    geo_mixer_set_raw(1);
    geo_init();
    if (!geo_bios_load_mem(bios, length)) return -1;
    if (!geo_neo_load(rom, size)) return -2;
    geo_input_set_callback(0, pad);
    geo_input_set_callback(1, pad);
    geo_input_sys_set_callback(0, coin);
    geo_input_sys_set_callback(1, start);
    geo_input_sys_set_callback(2, cabinet);
    geo_input_sys_set_callback(3, switches);
    geo_reset(1);
    return 1;
}

const uint32_t *step(unsigned buttons, unsigned system) {
    keys = buttons;
    system_keys = system;
    words = 0;
    geo_exec();
    return pixels;
}
