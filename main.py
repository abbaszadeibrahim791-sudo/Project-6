import random
def millioner_game():
    questions={
        "Azerbaycanin paytaxti hansidir?": "Baki",
        "Qarabag klubunun en bahali oyuncusu kimdir?": "Kady Borges",
        "Qarabagin bas mesqcisi kimdir?": "Qurban Qurbanov",
        "Qarabagin hal-hazirda cempionlar liqasinda nece xali var?": "7",
        "Qarabagin novbeti oyunu kimledir?": "Napoli",
        "Qarabagin chelseyla oyunu nece bitdi?": "2-2",
        "Qarabgin nece milyon deyeri var?": "25",
        "Orxan nece usaqdir?": "Super",
        "Qarabag klubunun prezidenti kimdir?": "Tahir Gozel",
        "Qarabgin esas heyet qapicisi kimdir?": "Matheus Kochalski"
    }
    mukafat=[100,200,300,400,500,1000,1500,2000,5000,10000]
    print("Salam,bu oyunda size ugurlar!")
    toplam=0
    say=0
    while say<10:
        say+=1
        question=random.choice(list(questions.keys()))
        correct_cvb=questions[question]
        print(f"Sual {say}: {question}")
        while True:
            try:
                cvb=input("Cavab? ").strip()
                if cvb.lower()==correct_cvb.lower():
                    print("Cavab duzdur!")
                    toplam+=mukafat[say-1]
                    print("Qazandiginiz:", mukafat[say-1])
                    print("Toplam:", toplam, "\n")
                    break
                else:
                    raise ValueError("Cavab sehvdirrr!!!")
            except Exception as e:
                print(e)
        del questions[question]
    print("Suallar bitdi")
    print("Senin toplam qazandigin:", toplam)
millioner_game()