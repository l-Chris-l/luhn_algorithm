def verify_card_number(card_number):
    sum_of_odd_numbers = 0
    card_number_reversed = card_number[::-1]
    odd_digits = card_number_reversed[::2]
    for digit in odd_digits:
        sum_of_odd_numbers += int(digit)
    
    sum_of_even_numbers = 0
    even_digits = card_number_reversed[1::2]
    for digit in even_digits:
        number = int(digit) * 2
        if number >= 10:
            number = (number // 10) + (number % 10)
        sum_of_even_numbers += number
    
    total_sum = sum_of_even_numbers + sum_of_odd_numbers
    return total_sum % 10 == 0