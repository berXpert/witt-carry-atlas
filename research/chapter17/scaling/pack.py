"""Convert the raw sparse endpoint census into the small replay inputs."""
import gzip
def pack(n,raw,dest):
    name=raw/('all'+str(n))
    pairs=sorted([s.split() for s in name.with_suffix('.pairs').read_text().splitlines()])
    active=sorted({int(k) for i,j,*D in pairs for k in D})
    rows={i:dict(tuple(map(int,s.split(':'))) for s in r) for i,*r in map(str.split,name.with_suffix('.rows').read_text().splitlines())}
    def digits(i,axes):return ''.join(str(rows[i].get(k,0)) for k in axes)
    context=sorted(set(k for row in rows.values() for k in row)-set(active))
    out=['\t'.join(map(str,active))]
    extra=['\t'.join(map(str,context))]
    for i,j,*D in pairs:
        assert [k for k in active if rows[i].get(k,0)!=rows[j].get(k,0)]==list(map(int,D))
        out.append('\t'.join([i,j,digits(i,active),digits(j,active)]))
        if n in (12,16,20):
            c=digits(i,context)
            assert c==digits(j,context)
            extra.append(c)
    raw1=('\n'.join(out)+'\n').encode()
    raw2=('\n'.join(extra)+'\n').encode()
    a=dest/f'{n}.tsv'
    b=dest/f'{n}.ctx.gz'
    a.write_bytes(raw1)
    if len(extra)>1:b.write_bytes(gzip.compress(raw2,mtime=0))
