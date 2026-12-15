# PROJECT: FRANCE GOAL & CONSISTENCY SIMULATOR
# Created through pure creativity to simulate my real-life plan:
# learning Python with discipline at 16, getting a Junior job at 18,
# and saving 7,500€+ to move and study in France.
priorities = ["Learn python", "Inmersion", "20 candles", "Practice writing in a computer"]
priorities.remove("20 candles")
priorities.append("Be kind")
most_priorities = priorities
print(most_priorities)
if "scrolling" in most_priorities:
    print("You must avoid that!")
else:
    print("Great! those are nice and wisest  choices")
days_of_consistence = 0
while True:
    days_of_consistence += 1
    if days_of_consistence == 30:
        print(f"Wow you doing well! keep moving i want more than that: {days_of_consistence}days_of_consistence")
        days_of_consistence += 10
    if days_of_consistence == 360:
        print(f"wow so dicipline! look that {days_of_consistence} days of consistency")
        break
#Now making a check to our progress
if days_of_consistence == 360:
    priorities.remove("Learn python")
    print("Now we will have our new  job")
    priorities.append("Work on python ")
    print(priorities)
else:
    print("Keep going you can do it!")
print(f" now keep working o on those  things: {priorities}")
#The permision to work on python
permision = int(input("How old are you?" )) >= 18
needed_a_vip = str(input("are you vip?" )).lower() == "si"
story_in_python = str(input("Do you have a story to demostrate your capacity?" )).lower() == "si"
if (needed_a_vip  or story_in_python) and permision:
    print("Wow we need this guest let him in")
else:
    print("Sorry you don't have the requirment permision to allow enter in our company")
#Now let tell him the rule of the company
rule_of_the_company = ["Don't talk", "You can work every place you want", "and finally do your best"]
print(rule_of_the_company)
allow_to_change = str(input("what do you want to change?" )) != "nothing" #knowing that he is not allow to do that
if allow_to_change:
    print("Pls be kind and responsible")
else:
    print("You are very responsible, keep like this!")
#After find a Job, we need to know how much money do we need ti save each month to get  8000€
money_earn_each_month = 1000
#Now we must split to discoverd what function
thirty_percent_for_dady = money_earn_each_month * 0.30
thirty_percent_mine = money_earn_each_month * 0.30
twenty_percent_saving = money_earn_each_month * 0.20
twenty_percent_invertion = money_earn_each_month * 0.20
print(f" 30% of the money: {thirty_percent_for_dady},  mine: {thirty_percent_mine}, 20% saving: {twenty_percent_saving}, and finally 20% invertion {twenty_percent_invertion}")
while True:
    amount_saving_each_month = int(input("How much money will you save each month?" )) 
    amount_saving_each_month *= 12
    after_a_year =     amount_saving_each_month
    if after_a_year >= 7500:
        print(f" we have the amount of money needed to do our trip to France since we have  {after_a_year}!")
        break
    else:
        print(f"You have another oportunities this amount {after_a_year} will be not enough!")
        
    

    
