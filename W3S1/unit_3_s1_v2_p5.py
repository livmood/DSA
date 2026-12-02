'''
You have a watchlist consisting only of uppercase English letters representing movies. Each movie is represented by a unique letter.

You can apply some operations to this watchlist where, in one operation, you can remove any occurrence of one of the movie pairs "AB" or "CD" from the watchlist.

Return the minimum possible length of the modified watchlist that you can obtain.

Note that the watchlist concatenates after removing the movie pair and could produce new "AB" or "CD" pairs.

def min_remaining_watchlist(watchlist):
  pass
Example Usage:

print(min_remaining_watchlist("ABFCACDB")) 
print(min_remaining_watchlist("ACBBD")) 

Understand:
    Input: an array of uppercase english letters
    Output: an integer

Plan:
    use a stack!
    so, if the current letter is a B or a D, peek the stack:
        if stack shows corresponding pair, then pop it and remove the current letter.
        else, push current letter onto stack.
    continue until reach the end of the string 
    return the length of the stack.
'''

# Implementation needs to be cleaner. 

def min_remaining_watchlist(watchlist):
  stack = []
  indx=0
  for char in watchlist:
    stack.append(char)
  return len(stack)

print(min_remaining_watchlist("ABFCACDB")) 
print(min_remaining_watchlist("ACBBD"))