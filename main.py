import os, bisect
name, = os.listdir('/input')
out = open('/output/' + name[:-2] + 'out', 'w')
for line in list(open('/input/' + name))[2::2]:
    result = []
    for value in map(int, line.split()):
        i = bisect.bisect(result, value - 1)
        result[i:i + 1] = [value]
    print(len(result), file=out)
