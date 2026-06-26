class node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.previous = None
        self.next = None

    
    



class LRUCache:

    def __init__(self, capacity):    
        sentinelBeginning = node("Sentinel1", "vorne")
        sentinelSchluss = node("Sentinel2","hinten")
        sentinelBeginning.next = sentinelSchluss
        sentinelSchluss.previous = sentinelBeginning

        self.sentinelHead = sentinelBeginning
        self.sentinelEnd =sentinelSchluss
        self.lookup = {}
        self.capacity = capacity

    def aushaken(self, node):
        node.previous.next = node.next
        node.next.previous = node.previous

    def deleteEnd(self):
        del self.lookup[self.sentinelEnd.previous.key]
        self.aushaken(self.sentinelEnd.previous)
        
    
    def pushFront(self, node):
        node.previous = self.sentinelHead
        node.next = self.sentinelHead.next
        self.sentinelHead.next.previous = node
        self.sentinelHead.next = node
        



    def put(self, key, value):
          
        if self.get(key):
            self.aushaken(self.lookup[key])
            self.pushFront(self.lookup[key])
            self.lookup[key].value = value
        
        else:
            if self.capacity < 1:
                self.deleteEnd()
                self.capacity += 1
            newNode = node(key, value)
            self.pushFront(newNode)
            self.lookup.update({key : newNode})
            self.capacity -=1
        
        


    
    def get(self, key):
        if key in self.lookup:
            print(self.lookup[key].value)
            self.aushaken(self.lookup[key])
            self.pushFront(self.lookup[key])
            return self.lookup[key].value
        else:
            print("Key nicht im Cache")
            return False




#Strutur Lookup:

#lookup = {key1. : node1,
#          key2. : node1,
#          }