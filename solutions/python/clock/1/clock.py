from datetime import time
from math import floor

class Clock:
    clock_time = None
    
    def __init__(self, hour, minute):
        self.clock_time = update_time(hour, minute)
        
    def __repr__(self):
        return f"Clock({self.clock_time.hour}, {self.clock_time.minute})"

    def __str__(self):
        return f"{self.clock_time.hour:02d}:{self.clock_time.minute:02d}"

    def __eq__(self, other):
        return all([self.clock_time.minute == other.clock_time.minute,self.clock_time.hour == other.clock_time.hour])

    def __add__(self, minutes):
        return Clock(self.clock_time.hour, self.clock_time.minute + minutes)

    def __sub__(self, minutes):
        return Clock(self.clock_time.hour, self.clock_time.minute - minutes)

def update_time(hour, minutes):
    total_minutes = (hour * 60) + minutes
    return time((total_minutes // 60) % 24, total_minutes % 60)   