from .main import instrument

class MUX28(instrument):

    def __init__(self, com_port, **kwargs):
        super().__init__(com_port, baud_rate=115200, **kwargs)
        self.model = 'Arduino MUX'
        self.type = 'MUX'
        if self.verbose == True:
            print(f'{self.model} connected on {com_port} at {self.baud_rate} bits/s')

    def electrode(self,n):
        if n not in range(1,29):
            raise ValueError('Electrode n must be between 1 and 28')
        self.send_comm(n)
        
    def ida(self,n):
        n += 100
        if n not in range(101,115):
            raise ValueError('IDA n must be between 1 and 14')
        self.send_comm(n)

    def gen(self,n):
        n_gen = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
        if n not in range(1,15):
            raise ValueError('Generator n must be between 1 and 14')
        self.send_comm(n_gen[n-1])

    def coll(self,n):
        n_coll = [15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28]
        if n not in range(1,15):
            raise ValueError('Collector n must be between 1 and 14')
        self.send_comm(n_coll[n-1])

    def send_comm(self,n):
        self.ser.write(bytes(f'<{n}>', 'utf-8'))
        msg = self.ser.readline()
        if self.verbose == True:
            print(msg.decode('utf-8'))

    def gen_all(self):
        self.send_comm(100)
    
    def coll_all(self):
        self.send_comm(200)

    def all_gen_col(self):
        self.send_comm(300)

    def all(self):
        self.send_comm(400)