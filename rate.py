#!/usr/bin/env python3

# File: rate.py

"""
Aim is to convert minutes per mile as reported by FitBit
into miles per hour.
"""
import datetime
date = str(datetime.datetime.now())[:10]
#print(str(now)[:10])
#exit()
res = [f"Results for {date}",]
lap = 1
while True:
    print("Enter minutes space seconds" +
          "(blank if no more entries:)")
    pace = input("mm ss: ")
    if not pace: break
    pace = [int(value) for value in pace.split()]
#   print(f"{pace[0]=}  {pace[1]=}")
    minutes = pace[0] + pace[1]/60
    hours = minutes/60
#   hours = (pace[0] + pace[1]/60)/60
    res.append(f"Lap {lap}:")
    res.append(f"    {minutes:.3} minutes/per mi")
    res.append(f"    {1/hours:.3} mph")
    lap += 1
for line in res:
    print(line)



