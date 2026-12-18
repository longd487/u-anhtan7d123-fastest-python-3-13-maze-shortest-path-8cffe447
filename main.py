import os,glob
def solve(data):
    out=[]
    for block in data.split(b'\n\n'):
        if not block.strip():
            continue
        rows=block.strip(b'\n').split(b'\n')
        C=len(rows[0]);W=C+2
        grid=bytearray(b'#'*W)
        s=e=-1
        for r in rows:
            grid+=b'#';grid+=r;grid+=b'#'
        grid+=b'#'*W
        s=grid.find(83);e=grid.find(69)
        n=len(grid)
        da=[-1]*n;db=[-1]*n
        da[s]=0;db[e]=0
        fa=[s];fb=[e];ans=-1
        while fa and fb:
            if len(fa)>len(fb):
                fa,fb=fb,fa;da,db=db,da
            nf=[];ap=nf.append;g=grid
            for p in fa:
                d=da[p]+1
                for q in (p-1,p+1,p-W,p+W):
                    if g[q]!=35 and da[q]<0:
                        o=db[q]
                        if o>=0:
                            t=d+o
                            if ans<0 or t<ans:ans=t
                        else:
                            da[q]=d;ap(q)
            fa=nf
            if ans>=0:
                # any shorter meeting would need both frontiers shallower; levels grow by 1
                if fa and fb and da[fa[0]]+db[fb[0]]>=ans:
                    break
                if not fa or not fb:
                    break
        out.append(str(ans))
    return '\n'.join(out)+'\n'
def main():
    inp=glob.glob('/input/*.in')[0]
    data=open(inp,'rb').read()
    os.makedirs('/output',exist_ok=True)
    name=os.path.basename(inp)[:-3]+'.out'
    open('/output/'+name,'w').write(solve(data))
main()
