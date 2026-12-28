"""Numerical windows for the local comparison. Does not prove the transport."""
for n in (20,21):
    b=2*3**(n-1)
    mid=3*b//2
    budget=22*3**(n+3)+4
    # Recover the incoming budget independently by subtracting both shifts.
    endpoint=418*3**(n+3)+4
    shift=4*3**(n+7)
    baseline=8*3**(n+5)
    print(n,endpoint,shift,baseline,endpoint-shift-baseline)
    assert endpoint-shift-baseline==budget
    assert endpoint+1-30*3**(n+5)<17*3**(n+5)-1
    assert 2516>243*9+81 and 1058>243*3+81
    for j in range(n-6):
        B=b//3**j
        scale=3**(n-4-j)
        first=40*scale+4
        second=45*scale-1
        assert first<second<B
        if j:
            assert first<prev
        else:
            assert 3*b+first<4*mid
        prev=first
        print(j,B,first,second,mid//3**(j+1))
    assert 160*3**(n+1)+2*(4*mid)<budget
    k=3**(n-2)
    delta=3**(n-6)
    print('plus',k,delta,3*delta,3*(k+delta))
    # Through k+delta the positive second summand does not enter.
    assert 2*k+(k+delta)//3<8*k//3
    assert 9*delta<3*k
