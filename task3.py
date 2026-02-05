
friend_a = {"Python", "Cooking", "Hiking", "Movies"}
friend_b = {"Hiking", "Gaming", "Photography", "Python"}


common_interests = friend_a & friend_b          
all_interests = friend_a | friend_b              
unique_to_a = friend_a - friend_b                


print("Shared Interests (Common):", common_interests)
print("All Interests (Union):", all_interests)
print("Unique Interests of Friend A:", unique_to_a)
