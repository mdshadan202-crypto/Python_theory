day1={"mon","tue","wed"}
day2={"thu","fri","sat","sun","mon"}
print("day 1 union day 2", day1|day2)
print("the day 1 union day 2 is: ", day1.union(day2))
print("day 1 intersection day 2 is:", day1&day2)
print("the day 1 intersection day 2 is:", day1.intersection(day2))
print("day 1 difference day 2 is:", day1-day2)
print("the day 1 difference day 2 is:", day1.difference(day2))

#dictionary
d1={"name":"deepak","age":22,"city":"delhi"}
print(d1["name"])
d1["age"]=23
print(d1)
print(len(d1))
d1["country"]="india"
print(d1)
del d1["city"]
print(d1)

#tuple
L0=()
L1=(1,5,3,8,7)
L2=("shadan",153,54.4)
L3=("c","C++","python")
print(L0)
print(L1)
print(L2)
print(L3)
print(L2+L3)
print(L3*3)


L1=[1,5,7,3,2,5]
L2=['python','java','c','php']
L3=['deepak','h20',3990]
print(L1+L2)
print(L3*3)
print(L1[3])
print(L2[1:3])
print('python' in L2)
print('h2o' not in L3)
for i in L2:
    print(i)

L1=[1,5,7,3,2,5]
L2=['python','java','c','php']
L3=['deepak','h20',3990]
L1.sort()
print(L1)
L2.append('ruby')
print(L2)
L3.reverse()
print(L3)
L1.insert(2,10)
print(L1)
L2.remove('c')
print(L2)
L3.pop()
print(L3)
L1.count(5)
print(L1.count(5))
L2.index('java')
print(L2.index('java'))
L3.clear()

#tuplefunction
L1=(5,3,7,2,0,2,5,3,7)
print(max(L1))
print(min(L1))
print(sum(L1))
print(len(L1))
print(L1.count(2))
print(L1.index(2))
