import LRUCache


cache = LRUCache.LRUCache(2)
cache.put("a", 1)
cache.put("b", 2)
cache.get("a")
cache.put("a", 3)        
cache.get("a")
cache.put("c", 3)     
cache.get("b")




    #def put(self, key, value):
     #   
      #  if self.capacity == 0:
       #     node.deleteEnd(self.head)
        #else: 
         #   self.capacity -=1
#
 #       self.head = node.addAtBeginning({key:value}, self.head)



# if self.get(key) == -1:
#            if self.capacity == 0:
#                #Ende löschen
#                oldEnd = self.end
#                if oldEnd.previous:
#                    self.end = oldEnd.previous
#                    self.end.next = None
#                else:
#                    self.head = None
 #                   self.end = None
#                #Fehlt delete-Teil (hier wahrscheinlich)
#            else: 
#                self.capacity -=1
#
#            new_node = node({key:value})
#            new_node.next = self.head
#            if self.head:
#                self.head.previous = new_node
#            else:
#                self.end = new_node
#            self.head = new_node#

#            self.lookup[key] = self.head
 #       #es gibt den key schon   
#        else:
#            return