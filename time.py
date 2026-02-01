# def printnumber(n):
#     itteration = 0
#     print("The number entered by the user is ", n)
#     itteration+=1
#     print("Total itterations done by the code is ", itteration, "\n")

# printnumber(10)
# printnumber(20)
# print("\n With any 'n' the time taken by our code won't change")

# def OnTime(n):
#     itteration = 0
#     for i in range(1,n+1):
#         itteration+=1
#         print("When n is ",n," Itterations = ", itteration)

# OnTime(10)
# OnTime(20)
# OnTime(42)

# print("\nWith every 'n' the time taken and itterations will increase")

# def OnTime(n):
#     itteration = 0
#     for i in range(1,n+1):
#         for j in range(1,n+1):
#             itteration+=1
#             print("When n is ",n," Itterations = ", itteration)

# OnTime(10)
# OnTime(20)
# OnTime(42)

# print("\nWith every 'n' the time taken and itterations will increase")

# def ONSquareTime(n):
#     itteration = 0
#     for i in range(0,n):
#         for j in range(0,n):
#             print("*", end=" ")
#             itteration = 1
#         print("")
#     print("\nWhen n is ",n,"Itteration = ",itteration,"\n")

# ONSquareTime(5)
# ONSquareTime(4)
# ONSquareTime(3)

# print("\nWith every 'n' the time taken equals n^2")
# print("0(n^2)")

def OnTime(n):
    itteration = 0
    for i in range(1,n+1):
        for j in range(1,n+1):
            itteration+=1
        for k in range(1,n+1):
            print("Hi!")
OnTime(10)
OnTime(20)
OnTime(42)

print("\nWith every 'n' the time taken and itterations will increase")