#xargs

def add(*numbers):
    sum = 0
    for n in numbers:
        sum =sum+n
        print(sum)

add(1,2,3,4)
add(10,20,30,40,50)

#xxargs

def student(**details):
    print(details)

print(id=101,name="anis")
