from abc import ABC, abstractmethod

class Clock(ABC):
    @abstractmethod
    def show_time(self):
        pass