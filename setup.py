import csv
import random
import math

while True: 
    print("Number of Consumers")
    user_input1 = input("")
    try:
        num_consumers = int(user_input1)
        break
    except:
        print("Not an integer\n")

while True:
    print("Minimum endowment per good")
    user_input2 = input("")
    try:
        min_endowment = int(user_input2)
        break
    except:
        print("Not an integer\n")

while True:
    print("Maximum endowment per good")
    user_input3 = input("")

    try:
        max_endowment = int(user_input3)
        if max_endowment <= min_endowment:
            raise ValueError
        else:
            break
    except:
        print("Not an integer or max <= min\n")

while True:
    print("B-Skew")
    user_input7 = input("")
    try:
        skew = int(user_input2)
        break
    except:
        print("Not an integer\n")

while True:
    print("Minimum income")
    user_input4 = input("")
    try:
        min_income = int(user_input4)
        break
    except:
        print("Not an integer\n")

while True:
    print("Maximum income")
    user_input5 = input("")
    
    try:
        max_income = int(user_input5)
        if max_income <= min_income:
            raise ValueError
        else:
            break
    except:
        print("Not an integer or max <= min\n")

while True:
    print("Utility Function type\nCobb-Douglas = CD; Perfect Complements = PC; Perfect Substitutes: PS; Mix = M")
    user_input6 = input("")
    user_input6 = user_input6.upper()
    if user_input6 == "CD" or user_input6 == "PC" or user_input6 == "PS":
        function = user_input6
        break
    else:
        print("Unknown function\n")

def calc_mrs(endowment_A, endowment_B, utility_A, utility_B):
    u_a = float(utility_A)
    u_b = float(utility_B)
    a = float(endowment_A)
    b = float(endowment_B)
    mrs = (u_a/u_b)*(b/a)
    return mrs

consumers = ["Consumer No."]
endowments_A = ["A"]
endowments_B = ["B"]
incomes = ["Income"]
utility_functions = [["Utility A", "Utility B"]]
total_utilies = ["Total Utility"]
mrs = ["MRS"]

if function == "CD":
    for i in range(num_consumers):
        consumers.append(i + 1)
        endowment_A = random.randint(min_endowment, max_endowment)
        endowment_B = random.randint(min_endowment, max_endowment)*skew
        endowments_A.append(endowment_A)
        endowments_B.append(endowment_B)
        incomes.append(random.randint(min_income, max_income))
        utility_A = random.random()
        utility_B = 1 - utility_A
        individual_utility = [utility_A, utility_B]
        utility_functions.append(individual_utility)
        total_utility = math.pow(endowment_A,utility_A) * math.pow(endowment_B, utility_B)
        total_utilies.append(total_utility)
        mrs.append(calc_mrs(endowment_A, endowment_B, utility_A, utility_B))
else:
    print("WIP")
    raise ValueError
    
try:
    filename = input("File name: ")
except:
    print("Unknown error")
    raise ValueError

with open(filename + ".csv", "a") as file:
    consumerdata = csv.DictWriter(file, fieldnames=["Consumer No.", "A", "B", "Income", "Utility A", "Utility B","Total Utility", "MRS"])
    for consumer in range(len(consumers)):
        consumerdata.writerow({"Consumer No.": consumers[consumer], 
                               "A": endowments_A[consumer], 
                               "B": endowments_B[consumer], 
                               "Income": incomes[consumer], 
                               "Utility A": utility_functions[consumer][0], 
                               "Utility B": utility_functions[consumer][1], 
                               "Total Utility": total_utilies[consumer],
                               "MRS": mrs[consumer]})
