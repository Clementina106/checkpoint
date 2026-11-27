seed = 5

def irand():
    global seed
    seed ^= (seed << 13) & 0xffffff
    seed ^= (seed >> 17)
    seed ^= (seed << 5) & 0xffffff
    return float(seed) / 0xffffff


def shuffle(items):
  for i in range(len(items)):
    j = int(irand() * (i+1))
    items[i],items[j] = items[j],items[i]

def picking(items):
  player1 = items[:5]
  player2 = items[5:10]
  market = items[10:]
  table = market.pop(0)
def game(items):
   
  
items = [((n % 7) + 1, ['B', 'O', '+', '*', 'T'][n % 5]) for n in range(20)]
(shuffle(items))
print(picking(items))