
from collections import deque
def cardRevealinorder(cards):
    cards.sort()
    n = len(cards)
    queue = deque()
    queue.append(cards[n-1])
    
    for i in range(n-2,-1,-1):
       queue.appendleft(queue.pop())
       queue.appendleft(cards[i])
    revealed = []
    
    while queue:
        revealed.append(queue.popleft())
    return revealed        
print(cardRevealinorder([17,13,11,2,3,5,7]))

                       
                        
                       