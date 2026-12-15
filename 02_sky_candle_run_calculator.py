#A calculation to knows how many candles I'll have after a fee weeks, depend of the number of week'
days_doing_candles_run = int(input("How many days will you make candles run?"))
amount_of_candles_each_day = int(input("How many candles for each days?"))
result = days_doing_candles_run * amount_of_candles_each_day
print(f"This is how many candles do you'll have  before hallowing! {result} ")
#Now we want to know how many we'll have plusing this with our actual candles
actual_candles = 181
final_amount_of_candles = result + actual_candles
print(f"You'll have a big {final_amount_of_candles} candles! after plusing it with our actual candles: {actual_candles}")
#Now we need to know how many we'll have if we take some of this thanks of the spirit traveler who to buy it we need 183 candles
after_candles_run = final_amount_of_candles
spirit_traveler_price = 183
left_out = after_candles_run - spirit_traveler_price
print(f"Since we didn't miss the spirit traveler, who cost price was {spirit_traveler_price} ,for the event fo hallowin you'll have this amount of candles: {left_out}, because you could'nt  want to miss any spirit traveler, aja!")
if left_out >= 200:
    print("wow you have left out to much of candles for hallowin! since is much than two hundred")
else:
    print("I'm sorry little boy, now you must work hard , and make candle run, like this maybe you'll have some candles extra after hallowin!:)")