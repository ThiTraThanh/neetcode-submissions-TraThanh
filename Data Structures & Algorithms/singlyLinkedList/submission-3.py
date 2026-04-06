class ListNode:
    def __init__(self, val, next_node = None):
        self.val = val
        self.next = next_node

class LinkedList:
    
    def __init__(self):
        self.head = ListNode(-1)
        self.tail = self.head
    
    def get(self, index: int) -> int:
        curr = self.head.next #self.head là đang tạo 1 listnode, 
        i = 0
        while curr:
            if i == index:
                return curr.val
            i+=1
            curr = curr.next
        return -1 #dummy

    def insertHead(self, val: int) -> None:
        new_node = ListNode(val)
        new_node.next = self.head.next #node thu 0
        self.head.next = new_node
        if self.head == self.tail:
            self.tail = new_node

    def insertTail(self, val: int) -> None:
        self.tail.next = ListNode(val)
        self.tail = self.tail.next

    def remove(self, index: int) -> bool:
        i = 0
        pre = self.head
        while i < index and pre:
            i += 1
            pre = pre.next

        if pre and pre.next:
            if pre.next == self.tail:
                self.tail = pre
            pre.next = pre.next.next
            return True
        return False

    def getValues(self) -> List[int]:
        list = [] # khởi tạo list
        curr = self.head.next
        while curr:
            list.append(curr.val)
            curr=curr.next
        return list
