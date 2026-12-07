import random
import time
import hashlib



problems = {"Problema A": "¿Cuánto se mueve el precio en días de volumen alto, comparado con días de volumen habitual? tip: numpy.lib.stride_tricks.sliding_window_view",
            "Problema B": "¿Cuál fue la mayor caída desde un máximo previo y cuánto tardó en recuperarse? Tip: np.maximum.accumulate",
            "Problema C": "¿El precio se mueve más entre el cierre y la apertura siguiente, o durante la sesión? Tip: log(open/close) vs log(close/open)"}

def main():
    input_name = input("Enter your name: ")
    random.seed(int(hashlib.sha256(input_name.strip().lower().encode()).hexdigest(), 16))
    tickets = open("ticks.txt", "r").read().splitlines()
    your_ticket = random.choice(tickets)
    print("Your ticket is: ", your_ticket)
    
    problem = random.choice(list(problems.keys()))
    print("Your problem is: ", problem)
    print("Description: ", problems[problem])
    print("--------------------------------")

if __name__ == "__main__":
    main()
