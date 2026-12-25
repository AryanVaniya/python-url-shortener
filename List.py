result = []
def fList(my_list):
    for i in my_list:
        if isinstance(i,list):
            fList(i)
        else:
            result.append(i)


my_list = [1,[2,3],[4,[5,6]],7]
fList(my_list)
print(result)
