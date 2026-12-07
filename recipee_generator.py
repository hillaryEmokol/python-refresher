"""
Write a program that uses print statements to print the following recipe
 into the Output console. The text to print is already there,
 you just need to make it into code.
 Your code should print all five lines exactly the same as the example output below.
 Make sure that you don't change any of these existing text as everything,
  punctuation and casing all need to match!
"""
#receiving user measurements
flour = input("enter the amount of flour you require:")
yeast = input("enter the amount of yeast you require:")
water = input("enter the amount of water you require:")
dough_timer = input("set the timer for the dough to knead:")
salt = input("add the salt:")
dough_waiting_time = input("leave the dough to rise for:")
temperature =  input("Temperature to bake:")
bake_time = input ("bake for")

#output
print("1. Mix" +  "" +  flour + "g" + "" + "of Flour," + "" +  yeast + " Yeast and" + "" + water + "ml" + "Water in a bowl.")
print("2. Knead the dough for 10 minutes.")
print("3. Add" + "" +  salt + "g of Salt.")
print("4. Leave to rise for" + dough_waiting_time + " hours.")
print("5. Bake at" + "" + temperature + "degrees C for" +  bake_time + "" + "minutes.")