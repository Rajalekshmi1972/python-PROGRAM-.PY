list1 = []
list2 = []
m = int(input("Enter the limit of List1: "))
print("Enter the elements:")
for i in range(0, m):
 value = int(input())
 list1.append(value)

n = int(input("Enter the limit of List2: "))
print("Enter the elements:")
for i in range(0, n):
 value = int(input())
 list2.append(value)

print(list1, list2)

if len(list1) != len(list2):
    print("Both list1 and list2 are not of the same length")
else:
    if sum(list1) == sum(list2):
        print("The sum of both list1 and list2 are the same")
        list3 = [i for i in list1 if i in list2]
        print("Same members are:", list3)
    else:
        print("The sum of both list1 and list2 are not the same")
