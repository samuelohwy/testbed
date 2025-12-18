import csv 
import random 
import math

consumers = []

with open('test.csv', 'r', newline='') as file:
    dict_reader = csv.DictReader(file)
    for row in dict_reader:
        consumer_import = row
        consumers.append(consumer_import)
    file.close()

while True: 
    print("Number of time periods")
    user_input1 = input("")
    try:
        time = int(user_input1)
        break
    except:
        print("Not an integer\n")

while True: 
    print("Total number of consumers: ")
    print(len(consumers))
    user_input2 = input("Number of interactions per consumer\n")
    try:
        interactions = int(user_input2)
        break
    except:
        print("Not an integer\n")

def calc_util(A, B, alpha):
    if A <= 0 or B <= 0:
        return 0
    return (A**alpha)*(B**(1 - alpha))

def find_best_trade(principal, agent): #find best trade for ONE agent
    A_Pr, B_Pr, alphaPr, U_Pr, mrs_Pr = float(principal["A"]), float(principal['B']), float(principal['Utility A']), float(principal['Total Utility']), float(principal['MRS'])
    A_Ag, B_Ag, alphaAg, U_Ag, mrs_Ag = float(agent['A']), float(agent['B']), float(agent['Utility A']), float(agent['Total Utility']), float(agent['MRS'])
    ID_Pr, ID_Ag = principal['Consumer No.'], agent['Consumer No.']
    step = 0.5
    best_gain1 = 0
    best_result = {
        "ID_Pr": ID_Pr, "ID_Ag": ID_Ag, 
                    "A_Pr_new": A_Pr, "B_Pr_new": B_Pr,
                    "A_Ag_new": A_Ag, "B_Ag_new": B_Ag,
                    "U_Pr_new": U_Pr, "U_Ag_new": U_Ag,
                    "MRS_Pr_new": mrs_Pr, "MRS_Ag_new": mrs_Ag,
                    "gain1": 0, "gain2": 0,
                    "dA": 0, "dB": 0, 'A/B Ratio': 1,
                    "dMRS_Pr": 0, "dMRS_Ag": 0 
    }

    #cannot trade more than what you own
    max_A_trade = min(A_Pr, A_Ag) 
    max_B_trade = min(B_Pr, B_Ag)
    
    for dA in [i*step for i in range(-int(max_A_trade/step), int(max_A_trade/step)+1)]: #incrementally trade some A for some B
        for dB in [j*step for j in range(-int(max_B_trade/step), int(max_B_trade/step)+1)]:
            if dA == 0 and dB == 0:
                continue
    
            A_Pr_new = A_Pr - dA
            B_Pr_new = B_Pr + dB
            A_Ag_new = A_Ag + dA
            B_Ag_new = B_Ag - dB

            if A_Pr_new <= 0 or B_Pr_new <= 0 or A_Ag_new <= 0 or B_Ag_new <= 0:
                continue
            
            U_Pr_new = calc_util(A_Pr_new, B_Pr_new, alphaPr)
            U_Ag_new = calc_util(A_Ag_new, B_Ag_new, alphaAg)
            mrs_Pr_new = (alphaPr/(1 - alphaPr))*(B_Pr_new/A_Pr_new)
            mrs_Ag_new = (alphaAg/(1 - alphaAg))*(B_Ag_new/A_Ag_new)

            gain1 = U_Pr_new - U_Pr
            gain2 = U_Ag_new - U_Ag

            if gain1 > 0 and gain2 > 0 and gain1> best_gain1:
                best_gain1 = gain1
                best_result = {
                    "ID_Pr": ID_Pr, "ID_Ag": ID_Ag, 
                    "A_Pr_new": A_Pr_new, "B_Pr_new": B_Pr_new,
                    "A_Ag_new": A_Ag_new, "B_Ag_new": B_Ag_new,
                    "U_Pr_new": U_Pr_new, "U_Ag_new": U_Ag_new,
                    "MRS_Pr_new": mrs_Pr_new, "MRS_Ag_new": mrs_Ag_new,
                    "gain1": gain1, "gain2": gain2,
                    "dA": dA, "dB": dB, 'A/B Ratio': abs(dA/dB),
                    "dMRS_Pr": mrs_Pr_new - mrs_Pr, "dMRS_Ag": mrs_Ag_new - mrs_Ag 
                }
    return best_result

def trade(interactions, consumers, consumer, t):
        samples = []
        consumers_copy = list.copy(consumers)
        consumers_copy.remove(consumer)

        if interactions >= len(consumers_copy):
            interactions = len(consumers_copy)
        
        intake = random.sample(consumers_copy, interactions)
        while len(samples) != interactions:
            for person in intake:
                samples.append(person)
        trades = []
        best_overall_trade = None
        for person in samples:
            best_overall = 0
            trade = find_best_trade(consumer, person)
            trades.append(trade)
            for trade in trades:
                if trade['gain1'] > best_overall:
                    best_overall = int(trade['gain1'])
                    best_overall_trade = trade
                    best_overall_trade['t'] = t
        #return change in MRS, change in utility, amount of A transacted, amount of B transacted, buyer no., seller B no., time 
        return best_overall_trade

def update(t_tradedata, consumers):
    consumers_copy = list.copy(consumers)
    
    ID_Pr = t_tradedata['ID_Pr']
    ID_Ag = t_tradedata['ID_Ag']
    for consumer in consumers_copy:
        if consumer['Consumer No.'] == ID_Pr:
            consumer['A'] = t_tradedata['A_Pr_new']
            consumer['B'] = t_tradedata['B_Pr_new']
            consumer['Total Utility'] = t_tradedata['U_Pr_new']
            consumer['MRS'] = t_tradedata['MRS_Pr_new']
        elif consumer['Consumer No.'] == ID_Ag:
            consumer['A'] = t_tradedata['A_Ag_new']
            consumer['B'] = t_tradedata['B_Ag_new']
            consumer['Total Utility'] = t_tradedata['U_Ag_new']
            consumer['MRS'] = t_tradedata['MRS_Ag_new']
    return consumers_copy

total_interactions = []

for t in range(time):
    random.shuffle(consumers)
    for consumer in consumers:
        t_tradedata = trade(interactions, consumers, consumer, t)
        if t_tradedata != None:
            consumers = update(t_tradedata, consumers)
            total_interactions.append(t_tradedata)

with open("tradelogs.csv", "a") as file1:
    data = csv.DictWriter(file1, fieldnames = ["ID_Pr", "ID_Ag", 
                                               "A_Pr_new", "B_Pr_new", 
                                               "A_Ag_new", "B_Ag_new", 
                                               "U_Pr_new", "U_Ag_new", 
                                               "MRS_Pr_new", "MRS_Ag_new",
                                               "gain1", "gain2", 
                                               "dA", "dB", "A/B Ratio", 
                                               "dMRS_Pr", "dMRS_Ag", 
                                               "t"])
    data.writeheader()
    data.writerows(total_interactions)

with open("traderesults.csv", "a") as file2:
    consumerdata = csv.DictWriter(file2, fieldnames=["Consumer No.", "A", "B", "Income", "Utility A", "Utility B","Total Utility", "MRS"])
    consumerdata.writeheader()
    for consumer in consumers:
        consumer_no = consumer['Consumer No.']
        consumer_A = consumer['A']
        consumer_B = consumer['B']
        consumer_income = consumer['Income']
        consumer_UA = consumer['Utility A']
        consumer_UB = consumer['Utility B']
        consumer_TU = consumer['Total Utility']
        consumer_MRS = consumer['MRS']
        consumerdata.writerow({"Consumer No.": consumer_no, 
                               "A": consumer_A, 
                               "B": consumer_B, 
                               "Income": consumer_income, 
                               "Utility A": consumer_UA, 
                               "Utility B": consumer_UB, 
                               "Total Utility": consumer_TU,
                               "MRS": consumer_MRS})
