import sys   

class Queue:
    def __init__(self, queueSize):
        self.queueList = []
        self.queueSize = queueSize

    def isFull(self):
        if len(self.queueList) == self.queueSize:
            return True
        else:
            return False
    

    def Enqueue(self, value):
        if self.isFull():
            print("Queue is Full")
        else:
            self.queueList.append(value)

    def displayQueue(self):
        print("-------- Stack Elements --------")
        print(self.queueList)
        print("--------------------------------")

    def isEmpty(self):
        if self.queueList == []:
            return True
        else:
            return False

    def Dequeue(self):
        if self.isEmpty():
            return "Queue is Empty"
        else:
            return self.queueList.pop(0)

    def deleteQueue(self): #delete the queue
        self.queueList = []
        return "Queue is deleted"

    def peek(self):#it returns first element of queue 
        if self.isEmpty():
            return "Queue is Empty"
        else:
            return self.queueList[0]  


# Create stack object
size = int(input("Enter the size of queue: "))
QueueObj = Queue(size)        

# Menu loop
while True:
    print("1. Enqueu Element in queue")
    print("2. Display queue Elements")
    print("3. Check queue is Empty")
    print("4. Dequeue operation")
    print("5. Delete queue")
    print("6. Peek operation")
    print("7. Exit")

    choice = int(input("Enter Your choice: "))

    if choice == 1:
        val = int(input("Enter the value to push: "))
        QueueObj.Enqueue(val)

    elif choice == 2:
        QueueObj.displayQueue()

    elif choice == 3:
        print(QueueObj.isEmpty())

    elif choice == 4:
        print( QueueObj.Dequeue())

    elif choice == 5:
        print(QueueObj.deleteQueue())

    elif choice == 6:
        print(QueueObj.peek())   

    elif choice == 7:
        sys.exit()
#============================ 
# O(1)-Constant time 
# array[1,2,3,4,5]
# array[0]//takes constant time to access first element
# O(1)=constsnt //access a specific element in array
# O(N)=Linear // loop through array element
# O(LogN)=Logarithmic //find an elememt in sorted array
# O(N^2)=Quadratic//look every index in the array twice
# O(N)-Linear time
# array =([1,2,3,4,5])
# for element in array:
#     print(element)
#     lienar time since it is visiting every element of array
# O(LogN)=Loagarithmic time
# for index in range (0,len(array),3):
# print(array[index])
# //loagrithmic time since it is vising only some element
# O(N^2)=Quadratic time
# array=[1,2,3,4,5]
# for x in array:
#     for y in array:
#         print(x,y)
# looking at every index in the array twice
# O(2^N):Exponential time
# def fibonacci(n):
# if n<=1:
# return fibonacci(n-1)+fibonacci(n-2)
# O(2^N)=Double recursion in fibonacci
#                        time complexity              space complexity
# create stack               O(1)                              O(1)
# Push                     O(1)/O(n^2)                         O(1)
# Pop                          O(1)                           O(1)
# Peek                          O(1)                          O(1)
# isEmpty                        O(1)                         O(1)
# Delete Entire Stack              O(1)                       O(1)
# two way represend the stack  =array and linklist
# Stack using list 
#       -easy to implement
#       - speed problem when it grows
# Stack using Linked List
#       - fast performance
#       - implementation is not easy

# /////Queue
#                               time complexity   Space complexity  
# Create Queue                      O(1)                O(1)
# EnqueueO                          O(n)                O(1)
# Dequeue                           O(n)                O(1)
# Peek                              O(1)                O(1)
# isEmpty                           O(1)                O(1)
# Delete Entire Queue               O(1)                O(1)

# Queue using list 
#       -easy to implement
#       - speed problem when it grows
# Queue using Linked List
#       - fast performance
#       - implementation is not easy


