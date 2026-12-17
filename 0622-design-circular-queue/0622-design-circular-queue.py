class MyCircularQueue(object):

    def __init__(self, k):
        self.k = k 
        self.q = [0]*k 
        self.f = 0
        self.s = 0

    def enQueue(self, value):
        if self.isFull():
            return False 
        self.q[ (self.f+self.s)%self.k] = value 
        self.s+=1 

        return True 

        

    def deQueue(self):
        if self.isEmpty():
            return False 
        self.f =( self.f + 1) % self.k 
        self.s-=1 
        return True 
        

    def Front(self):
        if self.isEmpty():
            return -1 
        return self.q[self.f]
        

    def Rear(self):
        if self.isEmpty():
            return -1
        return self.q[ (self.f+self.s -1 )% self.k] 
        

    def isEmpty(self):
        if self.s == 0:
            return True
        return False     

    def isFull(self):
        if self.s == self.k:
            return True
        return False
        


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()
