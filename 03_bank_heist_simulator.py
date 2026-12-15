money_of_the_thief = 0
life = 5
alerta = 0.0

while life > 0:
    contraseña = input("What is the password Sr? ")
    if contraseña == "Love":
        print("Entraste!")
        break
    else:
        life -= 1
        print(f"You fail bro, {life} hearts left!")

if life == 0:
    print("Game over! The security blocked you forever.")
    alerta += 100
else:
    banco = 100000.00
    print(f"Bank vault unlocked! Available balance: €{banco}")
    
    while alerta < 100.0:
        cuenta_fantasma = float(input("How much money do you want to transfer to your ghost account? "))
        more_than_enough = banco * 0.70
        
        if cuenta_fantasma > banco:
            print("It's impossible! There isn't that much money in the bank.")
            alerta += 100
        elif cuenta_fantasma >= more_than_enough:
            print("Too greedy! You triggered the silent alarm!")
            alerta += 85.0
        else:
            alerta += 15.0
            money_of_the_thief += cuenta_fantasma
            banco -= cuenta_fantasma
            print(f"Transfer successful! Current alert level: {alerta}%")
            
            seguir = input("Do you want to steal more? (si/no): ").strip().lower()
            if seguir != "si":
                break

    if alerta >= 100.0:
        print("Oh no! The police have arrived! You got caught.")
    else:
        print(f"Ajajaj that was easy! Let's go home with: €{money_of_the_thief}")


            
      
          
       
      
        
    
