# local cafe wants a program which suggests the snack only if input is cookie or samosa, else show unavailable

snack_input = input("Enter your snack name : ").lower()

if(snack_input == 'cookie' or snack_input =='samosa'):
    print('available to order')
else :
    print("item unavailable :(")