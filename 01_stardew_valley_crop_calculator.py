#FIRST REAL PROJECT: CALCULATES CROP EARNING AND TOTAL PROFIT IN STARDEW VALLEY
#En ingles porque mi objetivo es ser poliglota viajar por el mundo, y hacer las personas sentirse en casa(no dire errsdicar el racismo se siente una pelea)
amount_of_dafodill = int(input("How many dafodill do you have?"))
amount_of_ham = float(input("How many ham do you have?"))
amount_of_blubery = int(input("How many Blubery do you have?"))
price_of_dafodill= int(input("¿cuales el precio de cada dafodill?"))
price_of_ham = int(input("what is the price of each ham?"))
price_of_blubery = int(input("what is the price of each blubery?")) 
total_price_of_dafodill = amount_of_dafodill * price_of_dafodill
print(f"Here it is  all of total money recieve for the dafodill :${total_price_of_dafodill}")
total_price_of_ham = amount_of_ham *price_of_ham 
print(f"And here  it is all of total money recieve for the ham :${total_price_of_ham}")
total_price_of_blubery = amount_of_blubery * price_of_blubery
print(f"And here it is all the money earn for the blubery:${total_price_of_blubery}")
total_money = total_price_of_dafodill + total_price_of_ham + total_price_of_blubery
print(f"!Felicidades por tu semana productiva! Tu ganancia es  de ${total_money} monedas")
tax = total_money * 0.10
ingreso_neto = total_money - tax
if ingreso_neto <= 400:
    print("it's not enought but who is (fiel) in some , will be (fiel)  in much")
print(f"Here it is Lewis Arigatou! Your ${tax}")
print(f"Now I have ${ingreso_neto} dollars, great!")
if ingreso_neto >= 500: 
     print("¡You did it! you are allow to play like a reward for your great job And with this money we will split it with the 3 jar: wealth growth jar(invertion and save money), life style jar(to enjoy life wisely) and gift jar(help people wisly")    
     growth_jar = ingreso_neto * 0.50
     print(f"Growth jar: ${growth_jar}")    
     enjoy_life = ingreso_neto * 0.40
     print(f"Enjoy life: ${enjoy_life}")
     gift_and_help_people = ingreso_neto * 0.10
     print(f"For help people ad give gift :${gift_and_help_people}")     
else:
    print("Ohh, don't feel bad, consistency is the key, keep going with kindness")
    

