"""Exhaustive finite checks of constructive recovery, n=1..10."""
for n in range(1,11):
    full=(1<<n)-1
    for m in range(1,full+1):
        z=m; steps=0
        while z!=full:
            j=next((i+1)%n for i in range(n) if z>>i&1 and not z>>((i+1)%n)&1)
            z|=1<<j; steps+=1
        assert steps==n-m.bit_count()
print("2036 nonzero masks verified")
