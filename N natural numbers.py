N=int(input("Enter a positive integer(N):"))
if N<1:
    print("Please enter a positive integer")
else:
    total_sum=N*(N+1)//2
    print(f"The sum of the first{N} natural number is:{total_sum}")