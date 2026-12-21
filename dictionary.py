import pprint
laptop = {
    "Brand": "Apple", "Model": "MacBook Pro", "Size": "13"
}

'''laptop['Size'] = 16'''
#modifying muliple values
laptop.update({"Model": "MacBook Air", "Size": "17", "color":"space Gray"})
del laptop["Size"]
# a = laptop.pop("Brand")
# print(a)
print(len(laptop))


#iterating through dictionaries

#extracting keys
for i in laptop.keys():
    print(i)
#extracting keys    
for i in laptop.values():
    print(i)
#extracting keys and values
for i,j in laptop.items():
    print(i,j)
#safe value retrival with get 
print(laptop.get('brand','key not found'))

#set default method
a =laptop.setdefault('type','silver')
print(a)
    
print(laptop)
Employee = {
    'Robin': {'age':25,'salary':45000},
    'maryan':{'age':26,'salary':50000},
    'qase':{'age':26,'salary':50000},
    'adan':{'age':26,'salary':50000}
}
# Employee['maryan']['salary']=60000
# Employee['qase'].update({'salary':65000})
# Employee.pop('adan')
# del Employee['Robin']
# print("--------------")
for i in Employee.keys():
    print(i)

    
print(Employee.get('Robin').get('salary'))
print(len(Employee))
for name, details in Employee.items():
    details.update({'department': 'hr','country': 'kenya'})
   
for details in Employee.values():
    details.pop('department')   
pprint.pprint(Employee)

#printing only the keys inside every employees dict
for details in Employee.values():
    print(details.keys())
 #printing only the values inside every employees dict   
for details in Employee.values():
    print(details.values())
    
for i in Employee.keys():
    print(i)    
