import time
import winsound

print("Alarm will ring after 10 seconds...")

time.sleep(10)

print("WAKE UP! ALARM TRIGGERED!")
winsound.Beep(1000, 2000)