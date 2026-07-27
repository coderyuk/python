print('module imported')

test = 'test string'

def find_index(to_search, target):
  for i, value in enumerate(to_search):     #to find the index of a value in sequenceS
    if value == target:
      return i

  return -1
