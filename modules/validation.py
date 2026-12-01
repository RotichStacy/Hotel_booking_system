def get_int(prompt, minimum=1, maximum=None):
    while True:
        try:
            value = int(input(prompt))
            if value < minimum or (maximum is not None and value > maximum):
                print("Value out of range. Please try again.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a whole number.")

def get_text(prompt):
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("This field cannot be empty.")
