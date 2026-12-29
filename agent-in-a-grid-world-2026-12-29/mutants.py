"""Takes each rule of the permission step away once; a test must notice."""
import subprocess,pathlib,tempfile
src=pathlib.Path("gate.h").read_text()
M=[("ask: mission open","if(!g->open||step<0","if(step<0"),("ask: 50 steps","||step>=50",""),("ask: next step only","||step>=50||step!=g->used+1","||step>=50"),
("ask: low action","||action<0",""),("ask: high action","||action>6",""),("ask: forbidden cell","if(action<4&&target!=claimed&&forbidden[target])return 0;",""),
("use: mission open","if(!g->open||p->mission!=g->mission","if(p->mission!=g->mission"),("use: action","||p->action!=action",""),("use: next step only","||p->action!=action||step!=g->used+1","||p->action!=action"),
("use: seal","if(d)return 0;",""),("use: marks as used","g->used=step;",""),("use: closes at the end","if(action>=5)g->open=0;",""),("seal covers the action","memcpy(a+76,&action,4);",""),("seal covers the mission","memcpy(a+64,&mission,8);",""),("seal covers the step","memcpy(a+72,&step,4);",""),("use: mission","||p->mission!=g->mission",""),("use: step","||p->step!=step","")]
def run(text,d):
    f=pathlib.Path(d)/"g.h";f.write_text(text);b=str(pathlib.Path(d)/"t")
    subprocess.run(["gcc","-O2","-w","-DGATEFILE=\"%s\""%f,"test_gate.c","-o",b],check=True)
    r=subprocess.run([b],capture_output=True,text=True,timeout=120);return r.returncode,r.stdout
with tempfile.TemporaryDirectory() as d:
    c,o=run(src,d);print("unchanged:",o.strip().splitlines()[-1]);assert c==0
    for n,a,b in M:
        assert src.count(a)==1,n
        c,o=run(src.replace(a,b),d);print("noticed    " if c else "NOT NOTICED",n,"|",o.splitlines()[0] if c else "")
