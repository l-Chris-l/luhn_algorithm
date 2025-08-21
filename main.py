from luhn import verify_card_number

def clean_card_number():
    while True:
        card_input = input('Enter your card number: ').strip()
        cleaned = card_input.replace(' ', '').replace('-', '')
        if cleaned.isdigit():
            return cleaned
        
        else: print('Please enter digits only; you may include spaces or dashes.')
    

def main():
    print('Welcome to the Luhn algorithm project')
    while True:
        choice = input('Would you like to check verification of card number? \nType "yes" to continue or "exit" to quit: ').strip().lower()
        if choice == 'yes':
            card_number = clean_card_number()
            if verify_card_number(card_number): print('This card number is valid!')
            
            else: print('This card number is invalid.')
            

        elif choice == 'exit': print('Closing program, Goodbye!'); break

        else: print('Please type yes or exit')

if __name__ == '__main__':
    main()