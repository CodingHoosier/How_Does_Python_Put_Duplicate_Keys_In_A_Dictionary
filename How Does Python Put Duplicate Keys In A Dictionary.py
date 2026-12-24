# https://www.youtube.com/watch?v=SHoQAFYaHBY
# How Does Python Put Duplicate Keys In A Dictionary?
from collections.abc import Iterable
# Here's a simple dictionary to 
#  start with. It has three keys.
my_dict = {'a': 1, 'b': 2, 'c': 3}
print(f"start with {my_dict}")
# What if we try to 
#  add a duplicate key? 
#  Let's see what happens.
my_dict['b'] = 20
# What do we have now?
# Let's print it out.
print(f"after adding duplicate key:\n {my_dict}")
# We see that the duplicate key 
#  'b' has been updated 
#  to the new value 20, 
#  and the original 
#  value 2 has been replaced.
# What if we didn't want 
#  to lose the original value?
# Let's put the 
#  original value back,
#  using a list.
my_dict['b'] = [my_dict['b'], 2]
# Now we have a list 
#  as the value for key 'b'.
print(f"after putting original value back:\n {my_dict}")
# So, the trick is to use a list
#  as the value for that key, 
#  and append new values 
#  to that list instead of 
#  replacing the original value.
# We can check the 
#  data type of the value 
#  and if it's a list,
#  we can print out all 
#  the items in that list.
for key in my_dict:
    print(f"{key}:")
    if isinstance(my_dict[key], Iterable):
        print("It's a list...")
        for value in my_dict[key]:
            print(f"  {value}")
    else:
        # If it's not an iterable, 
        #  just print the value
        print(f"  {my_dict[key]}")
# So, it's been fun showing you this cool trick, and we hope you can use it in your own applications.
