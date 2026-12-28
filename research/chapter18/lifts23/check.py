"""Recompute every width on the original population and on widening the domain."""
from data import generate,f
from measure import sat,more,stats


def run(groups):
    assert len(groups)==8
    for (s,u,p),rows in sorted(groups.items()):
        src=f["observations"](s,u,p)
        target=src[2][81:]
        selected={(e,y) for e,y in rows if e[:30]==target}
        assert len(selected)==36 and {y[:91] for e,y in selected}==f["original"](src)
        assert all(y[:81]==f["prefix"](*src)[:81] for e,y in rows)
        low=f["prefix"](*src)
        assert f["step"](low,324,1)[:82]==low[:82]
        for e,y in rows-selected:
            assert all(i in (0,18,24) for i,a in enumerate(e[:25]) if a)
            assert target[:25] not in (e[:25],f["step"](e[:25],1215,0))
        full=sorted({a for a,y in selected})
        print("sup",s,u,p,"compressed e",*("".join(map(str,a[::3])) for a in full))
        assert len(full)==4
        initial={}
        for w in range(1,82):
            q=(w+2)//3
            keys=sorted({a[:w] for a in full})
            assert len(keys)==1+2*(w>=37)+(w>=55)
            for e in keys:
                label="".join(str(j) for j,a in enumerate(full) if a[:w]==e)
                raw={y[81:81+q] for a,y in selected if a[:w]==e}
                rs=stats(raw,q,u)
                orbit=sat(selected,e)
                assert len({y[0] for y in orbit | raw})==1
                ss=stats(orbit,q,u)
                assert rs[4]==rs[6] and ss[4]==ss[6]
                if w%3==1:
                    print(w,w+2,label,"raw",*rs,"sat",*ss)
                    initial[label]=rs,ss
                assert initial[label]==(rs,ss)
                if w<=24:
                    expanded={y[81:81+q] for a,y in rows if a[:w]==e}
                    assert stats(more(selected,e),q,u)==ss
                    ext=stats(expanded,q,u),stats(more(rows,e),q,u)
                    if ext!=(rs,ss):print("expanded",w,*ext[0],"sat",*ext[1])


if __name__=="__main__":
    run(generate())
