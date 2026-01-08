import time

def TextDelay(text):
  x = 0
  for char in text:
    print(text[x], end="")
    x += 1
    time.sleep(0.05)


