class LeetSpeak:
    lookups = {"A": ("4", "@"),
               "B": ("8", "|3"),
               "C": ("(", "<"),
               "D": ("|)", "[)"),
               "E": ("3", "€"),
               "F": ("|=", "ph"),
               "G": ("6", "9"),
               "H": ("|-|", "#"),
               "I": ("1", "!"),
               "J": ("_|", "_/"),
               "K": ("|<", "|{"),
               "L": ("1", "|_"),
               "M": ("//\\", "|/|"),
               "N": ("||", "//"),
               "O": ("0", "()"),
               "P": ("|*", "|o"),
               "Q": ("0_", "(,)"),
               "R": ("|2", "12"),
               "S": ("5", "$"),
               "T": ("7", "+"),
               "U": ("|_|", "(_)"),
               "V": ("\\/", "|"),
               "W": ("\\/\\/", "vv"),
               "X": ("><", "}{"),
               "Y": ("'/", "j"),
               "Z": ("2", "7_"),
               " ": (" ", " ")
               }
    def translate(user_input, user_input2: int):
        full_scentance = []
        if type(user_input2) != int:
            raise TypeError
        if user_input2 == 2:
            user_input2 = 0
        elif user_input2 == 3:
            user_input2 = 1
        elif user_input2 > 3 or user_input2 < 0:
            raise ValueError
        for char in user_input:
            converted = LeetSpeak.lookups[char][user_input2]
            full_scentance.append(converted)
            completed = ("".join(full_scentance))
        print(completed)




def main():
    user_input = input("Type a sentance -> ").upper()
    try:
        user_input2 = int(input("Type value (0 or 1) -> "))
    except:
        print("only int's please")
    LeetSpeak.translate(user_input, user_input2)




if __name__ == "__main__":
    main()


# 4 is an int 
# int is an adjective describing a variable
# 4 is a noun that aligns with that adjective 
    
# noun != adj