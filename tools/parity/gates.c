/* SPDX-License-Identifier: GPL-3.0-or-later
 * Stream verifier for the isolated door / key / fall experiment.
 * Operates on potential walkability before decoration and population. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int seed,depth;
static void check(int ok,const char *label) {
    if (!ok) {
        fprintf(stderr,"%s at seed %d, floor %d\n",label,seed,depth);
        exit(1);
    }
}
static void take(FILE *f,unsigned char *p,int n){check(fread(p,1,n,f)==(size_t)n,"short record");}
static int word(const unsigned char *p){return 256*p[0]+p[1];}
static int u16(FILE *f){unsigned char p[2];take(f,p,2);return word(p);}
static unsigned char tile[1024],seen[1024],type[1024];
static void visit(int p,int discover){
    static const int dirs[4]={-32,32,-1,1};
    int q[1024],h=0,t=0;
    memset(seen,0,sizeof seen);
    q[t++]=p;seen[p]=1;
    while (h<t){
        int pos=q[h++];
        check((pos&31)!=0 && (pos&31)!=31 && pos>=32 && pos<992,"open border");
        for (int d=0;d<4;d++){
            int next=pos+dirs[d],v=tile[next];
            if (seen[next] || v==4 || (v==6 && !discover) || (v>=9 && v<=11)) continue;
            q[t++]=next;seen[next]=1;
        }
    }
}
int main(int argc,char **argv){
    if(argc!=4){fputs("gates atlas.bin fullmap.bin policy.bin\n",stderr);return 2;}
    FILE *f=fopen(argv[1],"rb"),*g=fopen(argv[2],"rb"),*p=fopen(argv[3],"rb");
    check(f && g && p,"open input");
    int secret[25]={0},blocked[25]={0},keys[25]={0},fire[25]={0},pit[25]={0},fallback[25]={0};
    int totals[14]={0},rolls=0,nmaps=0,maxKeys=0,maxDoors=0,maxSecrets=0;
    for(seed=0;seed<65536;seed++){
        int nde=0,nse=0,nke=0,weak=0;
        for(depth=1;depth<=24;depth++){
            if (depth%5==0) continue;
            unsigned char a[30],b[6],c[10],rooms[500],links[1176],gates[294];
            take(f,a,30);take(g,b,6);take(p,c,10);
            int n=word(a+8),m=word(a+10),entrance=-1,exit_=-1;
            check(n>=8 && n<=100 && m<=294 && a[12]<n && a[13]<n,"dimensions");
            check(word(a)==seed && word(b)==seed && word(c)==seed && a[2]==depth &&
                  word(b+2)==depth && c[2]==depth && c[3]==m,"order");
            take(f,rooms,n*5);take(f,links,m*4);take(g,tile,1024);take(p,gates,m);
            memset(type,0,sizeof type);
            int pitRoom=0;
            for(int i=0;i<n;i++){
                unsigned char *r=rooms+5*i;
                check(r[0]<r[2] && r[2]<32 && r[1]<r[3] && r[3]<32,"bounds");
                for(int y=r[1]+1;y<r[3];y++)
                    for(int x=r[0]+1;x<r[2];x++)type[x+32*y]=r[4];
                pitRoom+=r[4]==7;
            }
            for(int i=0;i<1024;i++){
                if(tile[i]==7)entrance=i;
                if(tile[i]==8)exit_=i;
            }
            check(entrance>=0 && exit_>=0,"missing stairs");
            int locks=0,barricades=0;
            for(int i=0;i<m;i++){
                unsigned char *l=links+4*i;
                check(l[0]<n && l[1]<n && l[2]<32 && l[3]<32,"edge");
                int cell=l[2]+32*l[3],v=gates[i];
                check(v==1 || v==5 || v==6 || (v>=9 && v<=13),"door type");
                totals[v]++;
                if(v==6){secret[depth]++;nse++;}
                if(v==9)locks++;
                if(v==10 || v==11)barricades++;
                if(v==12){
                    unsigned char *u=rooms+5*l[0],*z=rooms+5*l[1];
                    check(u[4]==4 && z[4]==4,"merge role");
                    int x0=u[0]>z[0]?u[0]:z[0], y0=u[1]>z[1]?u[1]:z[1];
                    int x1=u[2]<z[2]?u[2]:z[2], y1=u[3]<z[3]?u[3]:z[3];
                    if(x0==x1) for(int y=y0+1;y<y1;y++)tile[x0+y*32]=1;
                    else for(int x=x0+1;x<x1;x++)tile[x+y0*32]=1;
                }else if(v!=1 && v!=13)nde++;
                tile[cell]=v;
            }
            check(locks==c[8]+pitRoom && barricades==c[9],"access items");
            keys[depth]+=c[8];fire[depth]+=c[9];nke+=c[8];rolls+=word(c+6);
            visit(entrance,0);
            if(!seen[exit_])blocked[depth]++;
            visit(entrance,1);
            check(seen[exit_],"required lock or barricade");
            for(int i=0;i<c[8]+c[9];i++){
                int cell=u16(p);
                check(cell<1024 && type[cell]==4 && seen[cell],"inaccessible guaranteed item");
            }
            int target=u16(p);
            if(weak){
                check(target<1024,"no landing");
                if(pitRoom){check(type[target]==7,"pit");pit[depth]++;}
                else {check(type[target]==4 && seen[target],"fallback");fallback[depth]++;}
            }else check(target==65534,"unexpected landing");
            weak=a[15];(void)u16(p); nmaps++;
        }
        if(nde>maxDoors)maxDoors=nde;
        if(nse>maxSecrets)maxSecrets=nse;
        if(nke>maxKeys)maxKeys=nke;
    }
    check(getc(f)==EOF && getc(g)==EOF && getc(p)==EOF,"trailing input");
    puts("floor\tsecret\trequires_search\tiron_keys\tflame\tpit\tfallback");
    for(int i=1;i<=24;i++)if(i%5)
        printf("%d\t%d\t%d\t%d\t%d\t%d\t%d\n",i,secret[i],blocked[i],keys[i],fire[i],pit[i],fallback[i]);
    fprintf(stderr,"OK %d maps, %d secret door rolls, max doors %d, max secrets %d, max keys %d\n",nmaps,rolls,maxDoors,maxSecrets,maxKeys);
    for(int i=0;i<14;i++)fprintf(stderr,"%d %d\n",i,totals[i]);
    return 0;
}
