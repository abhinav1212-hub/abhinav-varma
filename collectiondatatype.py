my_list =[1,2,3,4]
my_tuple =tuple(my_list)
print(my_tuple)


my_tuple =(5,6,7)
my_list =list(my_tuple)
print(my_list)


my_list =[1,2,3,3,4]
my_set =set(my_list)
print(my_set)

         
         
my_set ={10,20,30}
my_list =list(my_set)
print(my_list)




student ={'name':'john','age':20,'grade':'A'}
keys_list =list(student.keys())
print(keys_list)




student ={'name':'john','age':20,'grade':'A'}
values_list =list(student.values())
print(values_list)



student ={'name':'john','age':20}
items_list =list(student.items())
print(items_list)


for number in range(1,10):
    if number ==5:
        print("Breaking the loop at number 5")
        break
    print("Number:",number)
    
    
    
#list of even numbers
even_numbers=[]
for number in range (1,50):
    if number%2==0:
        even_numbers.append(number)
print(even_numbers)
        
        
        
numbers =[1,3,7,10,5,8]

for num in numbers:
    if num % 2 == 0:
        print("First even number found:",num)
        break
else:
    print("No even number found")



while True:
    user_input =input("Enter somthing (type 'abhinav' to quit): ")
    
    if user_input.lower() == 'abhinav':
        print("Exiting the loop. Goodbye!")
        break
    