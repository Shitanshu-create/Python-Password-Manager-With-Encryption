import random


user_input = int(input("Do You Want to Save Your Password(Press - 1 ) Or Find Your Password(Press - 2): "))




def encrypt(pswrd):
    q = ["##!", "$$#", "%$#", "@#$", "%$#", "@#$" ,"jhd","gdh", "dgh","etu","jag","kaj"]
    l = pswrd.split(" ")
    a = []
    for word in l:
        if len(word)>3:
            x = [i for i in word ]
            x.append(x[0])
            x.remove(x[0])
            x.insert(0, random.choice(q))
            x.append(random.choice(q))
            b = "".join(x)
            a.append(b)

        if len(word)<=3:
            word =  random.choice(q) +  word[::-1] + random.choice(q)
            a.append(word)

    c = " ".join(a)
    return (c)







def decrypt(pswrd):
    l = pswrd.split(" ")
    a = []
    for word in l:
        x = [i for i in word]
        x.pop(0)
        x.pop(0)
        x.pop(0)
        x.pop(-1)
        x.pop(-1)
        x.pop(-1)
        c = "".join(x)

        if len(c)>3:
            z = [i for i in c]
            z.insert(0, z[-1])
            z.pop(-1)
            f = "".join(z)
            a.append(f)

        if len(c)<=3:
            d = c[::-1] +  " "
            a.append(d)
    
    T = " ".join(a)
    return T




if(user_input == 1):
    Pass_detail = input("What is this Password For? : ")
    Password = input("Enter Your PassWord  : ")
    with open("Password.txt", "a") as UI:
        UI.write("\n" + f'{Pass_detail}' + " : " + f'{encrypt(Password)}')
elif(user_input == 2):
    a = input("Enter Your Encrypted Password : ")
    print(decrypt(a))
else:
    print("Invalid Input")
