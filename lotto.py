import random

# Funkcja logowania
def logowanie():
    PIN = "1111"  # przykładowy kod PIN
    for _ in range(3):  # maksymalnie 3 próby
        kod = input("Podaj kod PIN do programu Lotto: ")
        if kod == PIN:
            print("Logowanie udane!\n")
            return True
        else:
            print("Nieprawidłowy PIN. Spróbuj ponownie.\n")
    print("Przekroczono liczbę prób. Program zakończony.")
    return False

# Funkcja losowania jednego zakładu Lotto
def losowanie_lotto():
    liczby = random.sample(range(1, 50), 6)
    liczby.sort()
    return liczby

# Funkcja wyboru zakładów i wyświetlenia wyników
def gra_lotto():
    print("Wybierz rodzaj zakładu:\n1. Lotto")
    wybor = input("Twój wybór: ")
    if wybor != "1":
        print("Na razie dostępny jest tylko zakład Lotto.")
        return
    
    # Wybór liczby zakładów
    while True:
        try:
            ilosc = int(input("Podaj ilość zakładów (1-6): "))
            if 1 <= ilosc <= 6:
                break
            else:
                print("Podaj liczbę od 1 do 6.")
        except ValueError:
            print("Niepoprawna wartość. Podaj liczbę od 1 do 6.")
    
    # Losowanie i wyświetlanie wyników
    print("\nTwoje zakłady Lotto:")
    for i in range(1, ilosc + 1):
        liczby = losowanie_lotto()
        print(f"{i}. {liczby}")

# Główna część programu
if logowanie():
    gra_lotto()
