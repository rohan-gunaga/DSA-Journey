class MyQueue(object):

    def __init__(self):
        self.stack_1 = []
        self.stack_2 = []

        

    def push(self, x):
        self.stack_1.append(x)
       
        

    def pop(self):
        if not self.stack_2:
            while self.stack_1:
                self.stack_2.append(self.stack_1.pop())
                
        return self.stack_2.pop()
        

    def peek(self): 
        if not self.stack_2:
            while self.stack_1:
                self.stack_2.append(self.stack_1.pop())

        return self.stack_2[-1]
        
  
    def empty(self):
        return not self.stack_1 and not self.stack_2
       