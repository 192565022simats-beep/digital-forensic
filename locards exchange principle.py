from datetime import datetime
import os
import time

file = "evidence.txt"
ts = lambda t: datetime.fromtimestamp(t).strftime("%H:%M:%S.%f")[:-3]


open(file, "w").write("Confidential Data\n")
before = os.stat(file)
print(
    f"BEFORE | Access: {ts(before.st_atime)} | Modify: {ts(before.st_mtime)} |"
    f" Change: {ts(before.st_ctime)}"
)

time.sleep(1.5)  

_ = open(file).read()
open(file, "a").write("Suspect Trace\n")
after = os.stat(file)
print(
    f"AFTER  | Access: {ts(after.st_atime)} | Modify: {ts(after.st_mtime)} |"
    f" Change: {ts(after.st_ctime)}"
)


assert (
    before.st_mtime != after.st_mtime
), "No trace detected!" 
print("\n[!] Locard's Trace Confirmed: Metadata timestamps altered.")
os.remove(file)
