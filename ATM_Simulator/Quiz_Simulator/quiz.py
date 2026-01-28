# file_name = "quiz_list.txt"
# score = 0
# high_score = 0

# #LOAD HIGH SCORE
# def load_high_score():
#     try:
#         file = open("quiz_list.txt","r")
#         high = int(file.read())
#         file.close()
        
#     except:
#         pass
    
# #SAVE HIGH SCORE
# def save_high_score():
    
#         file = open("quiz_list.txt","w")
#         file.write(str(high_score))
#         file.close()
    
# def play_quiz():
#     global score
#     questions = [("prime minister of India"),("India national bird"),("pink city of India"),("2+2=?")]
    
    
#     answer = ["narender modi","peacock","jaipur","4"]   
#     for i in range(len(questions)):
#         print("\nQ.",questions[i])
#         user_answer = input("your answer:")
#         if user_answer == answer[i]:
#             score=score+1
#             print("Correct")
#         else:
#             print("wrong!!")

# #MAIN PROGRAM
# def main():
#     #global allows updating same high score
#     global high_score
#     #loads previous high score
#     load_high_score
#     #ask player name
# name = input("enter your name:")
# #start quiz
# play_quiz()
# #print final score
# print("\nQuiz over")
# print(name,"your score is :",score)
# #COMPARE THE SCORE WITH HIGH SCORE
# if score>high_score:
#     high_score=score
#     save_high_score
# else:
#     print("high score is: ",high_score)
# main()
    
file_name = "quiz_list.txt"
score = 0
high_score = 0


#LOAD HIGH SCORE
def load_high_score():
    global high_score
    try:
        file = open("quiz_list.txt","r")
        high_score = int(file.read())
        file.close()
    except:
        high_score = 0   # if file not found


#SAVE HIGH SCORE
def save_high_score():
    file = open("quiz_list.txt","w")
    file.write(str(high_score))
    file.close()


#PLAY QUIZ
def play_quiz():
    global score

    #Questions list must be tuples question + answer
    questions = [
        ("prime minister of India", "narender modi"),
        ("India national bird", "peacock"),
        ("pink city of India", "jaipur"),
        ("2+2=?", "4")
    ]

    for q, ans in questions:
        print("\nQ.", q)
        user_answer = input("your answer: ").lower()

        if user_answer == ans.lower():
            score = score + 1
            print("Correct")
        else:
            print("wrong!!")


#MAIN PROGRAM
def main():
    global high_score

    #loads previous high score
    load_high_score()

    #ask player name
    name = input("enter your name: ")

    #start quiz
    play_quiz()

    #print final score
    print("\nQuiz over")
    print(name, "your score is :", score)

    #COMPARE THE SCORE WITH HIGH SCORE
    if score > high_score:
        print("🎉 New High Score 🎉")
        high_score = score
        save_high_score()
    else:
        print("high score is: ", high_score)


#start program
main()

        
