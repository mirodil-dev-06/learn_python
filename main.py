def calc():
    ekran = ""  # displeyda ko‘rinadigan yozuv

    while True:
        print(f"\nEkran: {ekran}")
        print("Raqam yoki amal kiriting (+, -, *, /).")
        print("=  -> hisoblash")
        print("C  -> tozalash")
        print("Q  -> chiqish")

        tugma = input(">>> ")

        # chiqish
        if tugma.upper() == "Q":
            print("Dastur tugadi!")
            break

        # tozalash
        if tugma.upper() == "C":
            ekran = ""
            continue

        # hisoblash
        if tugma == "=":
            try:
                natija = eval(ekran)
                ekran = str(natija)
            except:
                ekran = ""
                print("Xatolik! Qayta urinib ko‘ring.")
            continue

        # faqat raqam yoki amal bo‘lishi shart
        if tugma in "0123456789+-*/.":
            ekran += tugma
        else:
            print("Noto‘g‘ri tugma!")

calc()
