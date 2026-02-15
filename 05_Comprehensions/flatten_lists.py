nested = [[1, 2], [3, 4], [5]]

flat_list = [ num for innerList in nested for num in innerList  ] 

print(flat_list)


