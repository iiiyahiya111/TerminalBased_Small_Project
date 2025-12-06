from quiz_database import questions
from quiz_database import options

c_score = 0

def is_corrext(u_given,ans_idx):
    return u_given.upper()==questions[ans_idx]["ans"]

for i in range(len(questions)):
    print(questions[i]['qn'])
    for j in options[i][0:len(options)]:
        print(j)
    print()
    s = input("Enter your answer (A/B/C/D) : ")
    if is_corrext(s,i):
        c_score+=1
    else: print("Wrong Answer!!!")
    print(f"Current score : {c_score}/5")
    print()

print(f"You have given {c_score} correct answer!")
print(f"Your markes is {(c_score/len(questions)) * 100}%")
