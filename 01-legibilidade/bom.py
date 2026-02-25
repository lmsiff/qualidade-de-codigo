DISCOUNT_RATES = {
    1: 0.05,
    2: 0.10,
    3: 0.20,
}

LOYALTY_DISCOUNT_AMOUNT = 15
LOYALTY_DISCOUNT_THRESHOLD = 100


def calculate_items_subtotal(items):
    return sum(item["price"] * item["quantity"] for item in items)


def apply_category_discount(subtotal, discount_category):
    discount_rate = DISCOUNT_RATES.get(discount_category, 0)
    return subtotal * (1 - discount_rate)


def apply_loyalty_discount(total, customer_total_purchases):
    if customer_total_purchases > LOYALTY_DISCOUNT_THRESHOLD:
        return total - LOYALTY_DISCOUNT_AMOUNT
    return total


def calculate_order_total(customer_total_purchases, items, discount_category):
    subtotal = calculate_items_subtotal(items)
    total_after_category_discount = apply_category_discount(subtotal, discount_category)
    final_total = apply_loyalty_discount(total_after_category_discount, customer_total_purchases)
    return final_total


if __name__ == "__main__":
    order_items = [
        {"price": 50, "quantity": 2},
        {"price": 30, "quantity": 1},
    ]
    customer_purchases = 150
    selected_discount_category = 2

    total = calculate_order_total(customer_purchases, order_items, selected_discount_category)
    print(f"Total do pedido: R$ {total:.2f}")
