PLAY = input(' PRESS ENTER TO START : ')
print('⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕ THE SPY BRAIN ⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕⁕')
print("")
print("")
print('----------------------------------- HOW TO PLAY ----------------------------------------')
print('')
print(' 🔅 This is the spy game in which spy target is to reach at the vault. ')
print("")
print(' 🔅 You have only max 5 valid moves to control spy to reach.  ')
print('')
print(' 🔅 You can either crawl(C) , run(R) , or  hide(H) at a one move. ')
print('')
print('')
print(' Move      Noise          Distance Decreased      ')
print('')
print(' Crawl     +10                  10                 ')
print(' Run       +30                  25                 ')
print(' Hide      -15                  0                  ')
print('')
print('')
print(' 🔅 You will win if you reached the vault  with noise less then 50 in five moves. ')
print("")
print(' 🔅 If noise becomes 50 or more than security alarm will buzzer and you will lose.  ')
print('')
print(' 🔅 recing the vault means distance left = 0 ')
print('------------------------------------------------------------------------------------------')
print("")
print('')



total_distance = 60
noise = 0 # max noise can only be up to 50

for i in range (1,6) :    # 5 moves will be given

     # genral single move
    while total_distance <=60 :
        print('')
        move = input(f' {i}  MOVE :  Crawl(C)    Run(R)    Hide(H)    : ')
        if move == 'C' :
            total_distance -= 10
            noise += 10
            print(f'distance left = {total_distance}  |  noise == {noise} | moves left = {5 - i} ')
            break
        elif move == 'R' :
            total_distance -=25 
            noise +=30
            print(f'distance left = {total_distance}  |  noise == {noise} | moves left = {5 - i} ')
            break
        elif move == 'H' and noise >= 10 :
            total_distance -= 0 
            noise -= 15
            print(f'distance left = {total_distance}  |  noise == {noise} | moves left = {5 - i} ')
            break
        elif move == 'H' and noise < 10 :
            total_distance -= 0 
            noise = 0
            print(f'distance left = {total_distance}  |  noise == {noise} | moves left = {5 - i} ')
            break    
        else :
            print(" Invalide Move ! ")

    print('-----------------------------------------------------------------------------------')
    print('')
    if noise >= 50 :
        print('==================================================================================')   
        print('')
        print('                    !! ⚠️⚠️⚠️⚠️ ALARM ⚠️⚠️⚠️⚠️ !!                             ')
        print('                          !! NOISE EXCEED !!                                     ')
        print('                           !!  YOU LOSE  !!                                      ')
        print('')   
        print('==================================================================================')     
        break


   # CLOSE GAME
if (noise < 50 and total_distance >0) :
    print('==================================================================================')
    print('')
    print('               !!!! ⚠️⚠️⚠️⚠️    OUT  OF  MOVES    ⚠️⚠️⚠️⚠️!!! ')
    print('                             😔😔 you lose 😔😔 ')  
    print('')   
    print('==================================================================================')
if noise < 50 and total_distance == 0 :
    print("                 😎😎😎😎   GENIUS !  VAULT UNLOCKED   😎😎😎😎 ")
    print('                 🤘🤘🤘🤘           YOU WON            🤘🤘🤘🤘 ')    
    print('')   
    print('==================================================================================')
