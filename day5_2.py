import sys
sys.setrecursionlimit(50000)

def biggest_div(number, div):
    count =  0
    while number > 0:
        number = int(number / div)
        count +=1 
    return count-1

def make_octagonal(number):
    if number == 0:
        return "0"
    final_number = ""
    big_div = biggest_div(number, 8)
    while big_div >= 0:
        digit = number//(8**big_div)
        number -= digit * 8**big_div
        final_number += str(digit)
        big_div -= 1
    return final_number


def add_button(button, total_count):
    
    content = button.replace("[", "").replace("]", "")
    if "*" in content:
        total_count = int(total_count)        
        number = int(content.replace("*", ""))
        total_count *= number
        
    elif "/" in content:       
        total_count = int(total_count)  
        number = int(content.replace("/", ""))
        total_count = int(total_count) // number
    elif "->" in content:
        number1, number2 = content.split("->", 1)
        total_count = total_count.replace(number1, number2)
    elif "oct" in content:        
        total_count = make_octagonal(int(total_count))
    elif "bksp" in content:
        total_count = total_count[:-1]
        if not total_count:
            total_count = "0"
    else:
        total_count += content
    return str(total_count)


button_list = ["[*7]" ,"[*5]" ,"[bksp]", "[1->9]", "[0->2]", "[9]", "[7]", "[oct]", "[/2]"]

unique_numbers = {0}

#recursive function that keeps branching out till it finds no new solutions
def find_new_branches(start="0"):
    for button in button_list:
        new_branch = add_button(button, start)
        value = int(new_branch)
        if value not in unique_numbers and value < 10000:
            unique_numbers.add(value)            
            find_new_branches(new_branch)
    return

find_new_branches("0")
print(sum(unique_numbers))








