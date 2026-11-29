from .main import instrument
import time

class Solenoid(instrument):

    def __init__(self, com_port, **kwargs):
        super().__init__(com_port, baud_rate=9600, **kwargs)
        self.model = 'Arduino Solenoid'
        self.type = 'Solenoid'
        if self.verbose == True:
            print(f'{self.model} connected on {com_port} at {self.baud_rate} bits/s')

    def on(self):
        self.send_comm(1)
        time.sleep(1)


    def off(self):
        self.send_comm(0)
        time.sleep(1)