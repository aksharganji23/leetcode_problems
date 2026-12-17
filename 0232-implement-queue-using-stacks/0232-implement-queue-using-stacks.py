class MyQueue(object):

    def __init__(self):
        self.stack = []
        self.stack_r  = []

    def push(self, x):
        self.stack.append(x) 
        
    def pop(self):
        self.peek()
        return self.stack_r.pop()
        

    def peek(self):
        if not  self.stack_r:
            for i in range(len(self.stack)):
                self.stack_r.append(self.stack.pop()) 
        return self.stack_r[-1]
        

    def empty(self):
        if self.stack or self.stack_r:
            return False 
        return True 
        
        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()
