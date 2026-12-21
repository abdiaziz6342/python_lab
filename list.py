fruits = ['banana', 'orange', 'mango', 'lemon','mango','mango','mango'] 
print(len(fruits))
fruits.append('apple')
fruits.insert(1,'grapes')
fruits.sort()
fruits.extend(['kiwi','pear'])
# fruits.reverse()
fruits.remove('banana')
fruits.pop(1)
print(fruits.count('mango'))

print(fruits)
