/* SPDX-License-Identifier: GPL-3.0-or-later
 * Independent exhaustive walkability check for atlas.py --geometry.
 * Input consists of seed, depth, final RNG (3 big-endian words) and 1024 cells.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int seed, depth;
static unsigned char record[1030];
static unsigned char *map = record + 6;

static void fail(const char *why, int pos) {
    fprintf(stderr, "seed %d depth %d cell %d: %s\n", seed, depth, pos, why);
    exit(EXIT_FAILURE);
}
static int word(int n) { return record[n]*256+record[n+1]; }

int main(void) {
    const int stride[] = {-32,-1,1,32};
    int cases=0, max[25]={0}, min[25]={0}, witness[25]={0}, walkable[25]={0};
    for (seed=0;seed<65536;seed++) for (depth=1;depth<=24;depth++) {
        if (depth%5==0) continue;
        if (fread(record,1,sizeof record,stdin)!=sizeof record) fail("short input",-1);
        if (word(0)!=seed || word(2)!=depth) fail("order",-1);
        int start=-1,end=-1,count=0;
        int distance[1024], queue[1024];
        for (int p=0;p<1024;p++) {
            distance[p]=-1;
            if (map[p]==4) continue;
            if (!((p&31)>0 && (p&31)<31 && p>=32 && p<992)) fail("open border",p);
            if (map[p]==7) {
                if (start!=-1) fail("duplicate entrance",p);
                start=p;
            } else if (map[p]==8) {
                if (end!=-1) fail("duplicate exit",p);
                end=p;
            } else if (map[p]!=1 && map[p]!=5) fail("unknown tile",p);
            count++;
        }
        if (start<0 || end<0) fail("missing stairs",-1);
        int head=0,tail=0;
        queue[tail++]=start;
        distance[start]=0;
        while (head<tail) {
            int p=queue[head++];
            for (int k=0;k<4;k++) {
                int next=p+stride[k];
                if (map[next]==4 || distance[next]>=0) continue;
                distance[next]=distance[p]+1;
                queue[tail++]=next;
            }
        }
        if (distance[end]<1) fail("unreachable exit",end);
        if (tail!=count) fail("unreachable cells",count-tail);
        int d=distance[end];
        if (seed==0 || d<min[depth]) min[depth]=d;
        if (d>max[depth]) {max[depth]=d; witness[depth]=seed;}
        walkable[depth]+=count;
        cases++;
    }
    if (getchar()!=EOF || ferror(stdin)) fail("trailing bytes or read error",-1);
    puts("depth\tmin_steps\tmax_steps\tfirst_max_seed\twalkable_cells");
    for(int i=1;i<=24;i++) if (i%5)
        printf("%d\t%d\t%d\t%d\t%d\n",i,min[i],max[i],witness[i],walkable[i]);
    fprintf(stderr,"OK %d connected maps\n",cases);
    return EXIT_SUCCESS;
}
