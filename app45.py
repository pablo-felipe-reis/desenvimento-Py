import time
print(time.time())
print(time.localtime())
x=time.localtime()
print(f'local time is {x.tm_hour}:{x.tm_min}:{x.tm_sec} {time.ctime()}')
                  