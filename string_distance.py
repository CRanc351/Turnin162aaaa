# Author: Cullen Rance
# GitHub username: CRanc351
# Date: 09-25-2025
# Description: Takes two arguments, a list of strings and a target string. Returns a dictionary where keys are strings
# from list and the value in the pair is the similarity to the target string.
# Initial list
my_string = ['red','yellow','blue']
# second list
target_string = ['redd','yellowish','bluer']
# import command from module, well a specific one as outlined in the first weeks module. We import fuzz from fuzzywuzzy
# if we left it with a symbol like *, we could import every single function from the module or even import a function
# but rename it to something else to avoid conflicts using the as command and renaming it.
from fuzzywuzzy import fuzz
# Main dictionary we want to print, with two nested dictionaries inside
Target_dictionary= {
    string:{
        #Gives us a singular item label for the second list which is strings, first list is string
    'target string': strings,
    'levenschtein number': fuzz.ratio(string,strings)}
    # For loop which goes through both lists and turns them into a dictionary pair.
    # the dictionary follows the desired format of target string: levenschtein number as a key-value pair.
    # run the for loop which goes through both lists and pairs their values together using the
    #  zip function with the levenschtein number
    # and we're done.
    for string, strings in zip(my_string, target_string)}
# similarity = fuzz.ratio(my_string, target_string), doesn't actually do anything, just a record of my first mistake
# it wrongly finds a singular ratio number between both lists
print(Target_dictionary)