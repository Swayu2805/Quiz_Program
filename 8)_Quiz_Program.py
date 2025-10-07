Quiz = {
    "Q1": {
        "QUE": "1) What is the main function of the Legislature?\nOPTIONS:\nA) To execute laws\nB) To interpret laws\nC) To make laws\nD) To enforce laws",
        "ANS": "C"
    },
    "Q2": {
        "QUE": "2) How many houses are there in the Indian Parliament?\nOPTIONS:\nA) One\nB) Two\nC) Three\nD) Four",
        "ANS": "B"
    },
    "Q3": {
        "QUE": "3) What are the two houses of the Indian Parliament?\nOPTIONS:\nA) Lok Sabha and Vidhan Sabha\nB) Rajya Sabha and Vidhan Parishad\nC) Lok Sabha and Rajya Sabha\nD) Lok Sabha and President",
        "ANS": "C"
    },
    "Q4": {
        "QUE": "4) Who is the presiding officer of the Lok Sabha?\nOPTIONS:\nA) Vice President\nB) Prime Minister\nC) President\nD) Speaker",
        "ANS": "D"
    },
    "Q5": {
        "QUE": "5) Who is the presiding officer of the Rajya Sabha?\nOPTIONS:\nA) Speaker\nB) Vice President\nC) Prime Minister\nD) Home Minister",
        "ANS": "B"
    },
    "Q6": {
        "QUE": "6) What is the maximum strength of the Lok Sabha?\nOPTIONS:\nA) 500\nB) 552\nC) 545\nD) 560",
        "ANS": "B"
    },
    "Q7": {
        "QUE": "7) How many members can the President nominate to the Rajya Sabha?\nOPTIONS:\nA) 10\nB) 12\nC) 15\nD) 20",
        "ANS": "B"
    },
    "Q8": {
        "QUE": "8) What is the tenure of the Lok Sabha?\nOPTIONS:\nA) 4 years\nB) 5 years\nC) 6 years\nD) 7 years",
        "ANS": "B"
    },
    "Q9": {
        "QUE": "9) Which house of Parliament is also called the 'Upper House'?\nOPTIONS:\nA) Lok Sabha\nB) Rajya Sabha\nC) Vidhan Sabha\nD) Legislative Assembly",
        "ANS": "B"
    },
    "Q10": {
        "QUE": "10) Who can dissolve the Lok Sabha?\nOPTIONS:\nA) Prime Minister\nB) Vice President\nC) President\nD) Chief Justice",
        "ANS": "C"
    },
    "Q11": {
        "QUE": "11) Who is the head of the Council of Ministers in India?\nOPTIONS:\nA) President\nB) Prime Minister\nC) Home Minister\nD) Speaker",
        "ANS": "B"
    },
    "Q12": {
        "QUE": "12) Who appoints the Cabinet Ministers in India?\nOPTIONS:\nA) Prime Minister\nB) Parliament\nC) President\nD) Chief Justice",
        "ANS": "C"
    },
    "Q13": {
        "QUE": "13) Cabinet Ministers are collectively responsible to whom?\nOPTIONS:\nA) President\nB) Rajya Sabha\nC) Lok Sabha\nD) Supreme Court",
        "ANS": "C"
    },
    "Q14": {
        "QUE": "14) Who is known as the 'First among equals' in the Cabinet?\nOPTIONS:\nA) Home Minister\nB) Prime Minister\nC) Finance Minister\nD) Speaker",
        "ANS": "B"
    },
    "Q15": {
        "QUE": "15) What happens when the Prime Minister resigns?\nOPTIONS:\nA) Parliament dissolves\nB) Cabinet continues\nC) Entire Council of Ministers resigns\nD) New Prime Minister is elected directly by people",
        "ANS": "C"
    },
    "Q16": {
        "QUE": "16) Who presides over Cabinet meetings?\nOPTIONS:\nA) Home Minister\nB) Prime Minister\nC) President\nD) Speaker",
        "ANS": "B"
    },
    "Q17": {
        "QUE": "17) Which article of the Indian Constitution mentions the Council of Ministers?\nOPTIONS:\nA) Article 74\nB) Article 76\nC) Article 80\nD) Article 82",
        "ANS": "A"
    },
    "Q18": {
        "QUE": "18) Who is responsible for the appointment of the Prime Minister?\nOPTIONS:\nA) President\nB) Parliament\nC) Supreme Court\nD) Election Commission",
        "ANS": "A"
    },
    "Q19": {
        "QUE": "19) Which body controls the Cabinet through 'No Confidence Motion'?\nOPTIONS:\nA) Rajya Sabha\nB) Lok Sabha\nC) Supreme Court\nD) President",
        "ANS": "B"
    },
    "Q20": {
        "QUE": "20) Who among the following is not a member of the Cabinet?\nOPTIONS:\nA) Minister of State\nB) Cabinet Minister\nC) Prime Minister\nD) Deputy Prime Minister",
        "ANS": "A"
    }
}

score = 0

for key,value in Quiz.items():
    print(value['QUE'])
    ANS = input("Answer?")
    
    if ANS.lower()==value['ANS'].lower():
        print('Correct')
        score=score+1
        print("Your Score is:"+str(score))
        print("")
        print("")
    else:
        print("Wrong!")
        print("The Answer is: "+value['ANS'])
        print("")
        print("")
print("You got "+str(score)+" out of 20 Question Correctly")
print("Your Percentage is :"+str(int(score/20*100))+"%")
        