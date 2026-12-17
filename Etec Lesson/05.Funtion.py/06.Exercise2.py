#Method 1
print("=====Welcome To The Colection=====")
print("Choose Someone Who You Love The Most")
def vote():
    voteA = 0
    voteB = 0
    while True:
        choice = input("Choose A or B and Q to Stop : ").lower()
        if choice=="a":
            voteA +=1
        elif choice=="b":
            voteB +=1
        elif choice=="q":
            break
        else:
            print("Invalid Choice, Please Choose Again!")


    print("Result Tableau")
    print(f"A : {voteA} votes")
    print(f"B : {voteB} votes")
    if voteA>voteB:
        print(" The Winner Goes To A.")
    elif voteB>voteA:
        print(" The Winner Goes To B.")
    else:
        print("No one Winner.")
vote()

#Method 2
def vote():
    voteA = 0
    voteB = 0
    while True:
        choice = input("Choose A or B and Q to Stop : ").upper()
        if choice=="A":
            voteA +=1
        elif choice=="B":
            voteB +=1
        elif choice=="Q":
            break
        else:
            print("Invalid Choice, Please Choose Again!")


    print("Result Tableau")
    print(f"A : {voteA} votes")
    print(f"B : {voteB} votes")
    if voteA>voteB:
        print(" The Winner Goes To A.")
    elif voteB>voteA:
        print(" The Winner Goes To B.")
    else:
        print("No one Winner.")
vote()