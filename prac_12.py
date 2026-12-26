def order_sorting(string):
    return int(string[1:])
def bio_data_sort_by_age(person):
    return person["Age"]


order_list = input() 
thislist = order_list.split(",")
print("Basic sorting  :", sorted(thislist))

sorted_by_length = sorted(thislist, key = len)

print("By len         :",sorted_by_length)

print("By value       :",sorted(thislist, key = order_sorting))


bio_data =[ {"name":"Faysal","Age": 15,"proffesion":"student"},
            {"name":"Adil","Age": 1 ,"proffesion":"Baby"},    
            {"name":"Emdad","Age": 61 ,"proffesion":"Engineer"},    
            {"name":"Aysha","Age": 22 ,"proffesion":"Businessman"}
            ]#dictionaries in a list
sorted_bio_data = sorted(bio_data, key = bio_data_sort_by_age)
for person  in sorted_bio_data :
    print("name",f"Age = {person["Age"]}",f"Proffesion = {person["proffesion"]}")





#insert(index,element)
#append(element)
#extend(the list)