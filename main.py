import os
line = "'Just wing it' at my own wedding speech - I winged it straight into calling my mother-in-law by my ex's name."
try:
    os.makedirs('/output', exist_ok=True)
    open('/output/entry.txt', 'w').write(line)
except OSError:
    pass
print(line)
