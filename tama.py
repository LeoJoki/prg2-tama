#gjorde tamagochi grabben till en klass där den status och actions är.
class tama:
    def __init__(self, namn, health, happiness, hunger, mess, age, sick):
        self.namn = namn
        self.health = health
        self.happiness = happiness
        self.hunger = hunger
        self.mess = mess
        self.age = age
        self.sick = sick

    #gjorde alla actions till methods

    def feed(self):
        print(f"Du matar {self.namn}.")
        self.hunger -= 30
        self.mess += 1

    def play(self):
        print(f"Du leker med {self.namn}.")
        self.happiness += 30
        self.hunger += 10
    
    def pet(self):
        print(f"Du klappar {self.namn}.")
        self.happiness += 10

    def clean(self):
        print(f"Du tvättar {self.namn}.")
        self.mess = 0

    #gjorde en ny action
    def doctor(self):
        self.sick = False

    #lade till ascii ansikten
    def faces(self):
        if self.happiness >= 70:
            print("(^ w ^)")
        elif self.happiness >= 50:
            print("(o w o)")
        elif self.happiness >= 25:
            print("(o ~ o)")
        else:
            print("(- ~ -)")

    #lade till att tamagochin kan bli sjuk
    def sickness(self):
        if self.mess >= 3:
            self.sick = True
    
    #gjorde så att statusarna inte kan gå över eller under vissa värden
    def statusLimit(self):
        if self.health > 100:
            self.health = 100
        if self.happiness > 100:
            self.happiness = 100
        if self.happiness < 0:
            self.happiness = 0
        if self.hunger > 100:
            self.hunger = 100
        if self.hunger < 0:
            self.hunger = 0

    #gjorde agingen till en method som också kollar om djuret ska bli sjukt
    def ageUp(self):
        self.sickness()
        if self.sick == True:
            self.hunger += 20
            self.happiness -= 10
            self.age += 1
        else:
            self.hunger += 10
            self.happiness -= 5
            self.age += 1
            self.health += 5
        self.statusLimit()

    #gjorde så att tamagochins hälsa går ned om den är för hungrig, ledsen eller smutsig
    def unhappy(self):
        if self.hunger >= 70 or self.happiness <= 30 or self.mess >= 3:
            self.health -= 10

pet = tama(input("Vad ska ditt husdjur heta? "), 100, 30, 50, 0, 1, False)

actions = ["feed", "play", "pet", "clean", "doctor"]

print(f"\nVälkommen! Ta hand om {pet.namn} väl.")

while pet.health > 0:

    # 1. STATUS
    # lade till att den visar ansikten och ålder och om den är sjuk.
    pet.statusLimit()
    print("\n" + "-"*30)
    pet.faces()
    print(f"STATUS FÖR {pet.namn.upper()}:")
    print(f"Hälsa:  {pet.health}/100")
    print(f"Glädje: {pet.happiness}/100")
    print(f"Hunger: {pet.hunger}/100")
    print(f"Smutsighet: {pet.mess}")
    print(f"Ålder: {pet.age}")
    if pet.sick == True:
        print(f"{pet.namn} är sjuk!")
    print("-" * 30)

    pet.ageUp()

    pet.unhappy()
    if pet.health <= 0:
        print(f"{pet.namn} dog :(")
        break

    print("\nVad vill du göra?")
    
    print(f"Alternativ: {actions}")

    val = input("Skriv vad du vill göra: ").lower()

    #ändrade alla actions så att de använder metoderna från tama klassen

    if val == "feed":
        pet.feed()
        
    elif val == "play":
        pet.play()

    elif val == "pet":
        pet.pet()

    elif val == "clean":
        pet.clean()
    
    elif val == "doctor":
        pet.doctor()
                
    else:
        print("Ogiltigt val! Djuret tittar förvirrat på dig och tiden går...")

# --- GAME OVER ---
print("(x - x)")
print("\n" + "="*30)
print(f"GAME OVER. {pet.namn} blev {pet.age} år, men har nu dött.")
print("="*30)