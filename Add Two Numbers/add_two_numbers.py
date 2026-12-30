# Problem: Add Two Numbers
# Approach: Linked List
# Description: Adds two numbers represented
# by linked lists and handles carry.
# Time Complexity: O(max(m, n))
# Space Complexity: O(max(m, n))

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        
        dummy=ListNode()
        current=dummy
        carry=0

        while l1 or l2 or carry:
            val1=l1.val if l1 else 0
            val2=l2.val if l2 else 0

            total=val1+val2+carry
            digit=total%10
            carry=total//10

            current.next=ListNode(digit)
            current=current.next

            if l1:
                l1=l1.next
            if l2:
                l2=l2.next

        return dummy.next

# ==========================================
# Helper Functions
# ==========================================

# Convert Python list into Linked List
def make_list(values):
    dummy = ListNode()
    current = dummy

    for value in values:
        current.next = ListNode(value)
        current = current.next

    return dummy.next


# Convert Linked List into Python list
def show_list(node):
    result = []

    while node:
        result.append(node.val)
        node = node.next

    return result

# ==========================================
# Test Code
# ==========================================

# Create linked lists
l1 = make_list([2, 4, 3])
l2 = make_list([5, 6, 4])

# Create Solution object
obj = Solution()

# Call the function
answer = obj.addTwoNumbers(l1, l2)

# Print the output
print("Output:", show_list(answer))