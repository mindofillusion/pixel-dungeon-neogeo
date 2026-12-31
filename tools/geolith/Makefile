# Run in a freshly extracted geolith-libretro tree.
CORE_DIR := .
include libretro/Makefile.common
CORE := $(filter-out ./libretro/libretro.c,$(SOURCES_C))
CFLAGS := -O2 -DZ7_ST -fPIC -fno-strict-aliasing $(INCFLAGS) $(FLAGS)
bench.so: bridge.o $(CORE:.c=.o)
	$(CC) -shared -Wl,-z,defs -Wl,-Bsymbolic -o $@ $^ $(LIBS) -lm
