from datetime import datetime
from clock import Clock

class DigitalClock(Clock):
    def show_time(self):
        now = datetime.now()
        print("The time is:", now.strftime("%H:%M:%S"))