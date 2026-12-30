import ctypes as C; from pathlib import Path
L=C.CDLL(str(Path(__file__).with_name("own.so")))
def search(a,b,ops,B,cache={}):
    k=len(ops); key=str(ops); A=cache.get(key)
    if A is None:
        cache.clear(); f=(C.c_int*(64*k))()
        for i,s in enumerate(ops):
            for j,p in enumerate(s): f[64*i+j]=p
        A=cache[key]=((C.c_int*k)(*map(len,ops)),f)
    U=C.c_uint16*8; p=(C.c_int*512)(); c=C.c_long(); n=L.own_search(U(*a),U(*b),k,A[0],A[1],64,C.c_long(B),p,C.byref(c))
    if n==-9: raise RuntimeError("path")
    return (None if n<0 else list(p[:n])),c.value
