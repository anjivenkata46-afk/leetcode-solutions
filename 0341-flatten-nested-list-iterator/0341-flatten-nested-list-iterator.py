class NestedIterator(object):
    def __init__(self, nestedList):
        # Push elements onto the stack in reverse order so the first element is on top
        self.stack = nestedList[::-1]
    
    def next(self):
        # Ensure the top of the stack is an integer (if hasNext wasn't called directly before)
        if not self.hasNext():
            return None
        return self.stack.pop().getInteger()
    
    def hasNext(self):
        # Keep unpacking lists until the top element is an integer or the stack is empty
        while self.stack:
            top = self.stack[-1]
            if top.isInteger():
                return True
            # Pop the list and push its elements in reverse order
            self.stack.pop()
            self.stack.extend(top.getList()[::-1])
        return False
        