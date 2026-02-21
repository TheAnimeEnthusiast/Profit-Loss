# Write to check if a person is buying oranges at 100 rs and later selling it at 120 rs. Find that he has profit or loss

originalPrice = float(input("What value did you buy the product at?"))

sellPrice = float(input("What value did you sell the product at?"))

if originalPrice < sellPrice:
    print(f"You made a profit! You made {sellPrice - originalPrice} dollars!")

else:
    print(f"You lost money. You lost {originalPrice - sellPrice} dollars.")