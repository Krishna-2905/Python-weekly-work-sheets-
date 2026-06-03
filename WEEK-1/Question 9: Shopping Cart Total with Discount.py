def calculate_total(prices, discount_percent=0):

    subtotal = sum(prices)

    discount_amount = (subtotal * discount_percent) / 100

    final_total = subtotal - discount_amount

    return {
        'subtotal': subtotal,
        'discount_amount': discount_amount,
        'final_total': final_total
    }


print(calculate_total([100, 200, 300]))
print(calculate_total([100, 200, 300], 10))