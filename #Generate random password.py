                              #Generate random password
import random
import string
random_password = random.choices(string.ascii_letters + string.digits, k=66) 
random_joined_password = "".join(random_password)
print(random_joined_password)                              