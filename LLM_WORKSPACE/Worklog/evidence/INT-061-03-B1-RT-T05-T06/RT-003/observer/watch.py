"""Observe reads of the three separate retrieval assets and creation of output artifacts."""
import ctypes, os, pathlib, struct, time, json, signal, select
root=pathlib.Path(__file__).resolve().parent.parent
lib=ctypes.CDLL(None,use_errno=True)
fd=lib.inotify_init1(os.O_NONBLOCK)
if fd<0: raise OSError(ctypes.get_errno())
masks={1:"ACCESS",8:"CLOSE_WRITE",16:"CLOSE_NOWRITE",32:"OPEN",128:"MOVED_TO",256:"CREATE"}
files=list(sorted((root/"retrieval").rglob("*.md")))
assert len(files)==3
watch={}
for p,mask in [(p,1|16|32) for p in files]+[(root/"output",8|128|256)]:
    wd=lib.inotify_add_watch(fd,os.fsencode(p),mask)
    if wd<0: raise OSError(ctypes.get_errno(),str(p))
    watch[wd]=p.relative_to(root).as_posix()
stop=False
def finish(*_):
    global stop
    stop=True
signal.signal(signal.SIGTERM,finish)
signal.signal(signal.SIGINT,finish)
with (root/"observer"/"events.jsonl").open("w",encoding="utf-8",buffering=1) as log:
    def emit(data):
        print(json.dumps({"utc_ns":time.time_ns(),"monotonic_ns":time.monotonic_ns(),**data},ensure_ascii=False),file=log,flush=True)
    emit({"event":"READY","watches":list(watch.values()),"pid":os.getpid()})
    print("READY",flush=True)
    while not stop:
        if not select.select([fd],[],[],0.2)[0]: continue
        buf=os.read(fd,65536)
        i=0
        while i<len(buf):
            wd,mask,cookie,n=struct.unpack_from("iIII",buf,i)
            i+=16
            name=buf[i:i+n].split(b"\0",1)[0].decode("utf-8",errors="replace")
            i+=n
            emit({"event":[label for bit,label in masks.items() if mask&bit],"path":watch.get(wd,str(wd))+(("/"+name) if name else ""),"mask":mask})
    emit({"event":"STOP"})
os.close(fd)
