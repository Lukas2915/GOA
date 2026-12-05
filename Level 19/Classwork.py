# 1) მოიყვანეთ შემდეგი ფუნქციების 
# გამოყენების  2-2 მაგალითი: sum, min, max და sorted, 
# sorted -  ფუნქციაა, რომელიც აკეთებს მასივის დალაგებას პატარიდან დიდამდე

# sum - ფუნქციაა, რომელიც (გამოიყენება Data Structure-ბთან) გვიჩვენებს მთელი მასივის ჯამს.
# min - ფუნქციაა, რომელიც გამოიყენება მთელი მასივის ყველაზე პატარა მონაცემის დასადგენად (int, boolean, float, str) 
# max - ფუნქციაა, რომელიც გამოიყენება მთელი მასივის ყველაზე დიდი მონაცემის დასადგენად (int, boolean, float, str) 


num_tuple = (135, 23.23, 335.31, 6, 3156, 6, 135)

print(max(num_tuple))
print(min(num_tuple))
print(sum(num_tuple))

name_list = ["lana", "lukas", "mark", "saba", "napaleon"]

print(max(num_tuple))
print(min(name_list))


#2
# print(sum(name_list))  თუ რამე - int ფუნქციაა sum და მაგას str მასივთან ვერ გამოიყენებ!

mixed_tuple = (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20)
total =0
for number in mixed_tuple:
    total += number
    
print( total)

#3
my_tuple = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
my_tuple = list(my_tuple + ("  Lukas Shatski",))
print(tuple(my_tuple))