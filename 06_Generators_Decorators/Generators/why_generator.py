# a function which counts to a number till it reaches


# def count_to(num):
#     numbers = []
#     count =1
#     for count in range(1,num+1):
#         numbers.append(count)
#         count +=1

#     return numbers

# num = int(input("Enter a number to count upto it: "))
# for n in count_to(num):
#     print(n)

# for smaller input numbers it will provide the output but if number is large for eg: 100000000000, it will throw memory error
# to make it work even for the larger inputs, instead of returning entire list, we use generator with yield to return and pause


# this function will be available till the loop exists.
def count_to(num):
    count =1
    for count in range(1, num+1):
        yield count
        count +=1

num = int(input("Enter num: "))

# if we don't use for loop and just called the function once, then first op is returned, and then in the next function call it resumes
# the function from where it stopped.

for n in count_to(num):
    print(n)

# this is will return one number and pause, then resumes


