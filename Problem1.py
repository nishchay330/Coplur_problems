def first_nr_number(string):
    count={}


    for char in string:
        if char in count:
            count[char] +=1
        else:
            count[char]=1


    for char in string:
        if count[char]==1:
            return char


    return -1

string =input()

print(first_nr_number(string))