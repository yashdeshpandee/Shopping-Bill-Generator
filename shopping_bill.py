import datetime
import random
import pyttsx3
import shop_data

customer = input("Customer name: ")

name1 = input("Item 1 name: ")
price1 = float(input("Item 1 price: "))
qty1 = int(input("Item 1 quantity: "))

name2 = input("Item 2 name: ")
price2 = float(input("Item 2 price: "))
qty2 = int(input("Item 2 quantity: "))

name3 = input("Item 3 name: ")
price3 = float(input("Item 3 price: "))
qty3 = int(input("Item 3 quantity: "))

total1 = price1 * qty1
total2 = price2 * qty2
total3 = price3 * qty3
items = {name1: total1, name2: total2, name3: total3}


subtotal = total1 + total2 + total3

# print("subtotal: ", subtotal)


gst = subtotal * shop_data.GST_RATE/100
final_bill = subtotal + gst

bill_no = random.randint(1000, 9999)
today = datetime.datetime.now().strftime("%d-%m-%Y")

print("=" * 44)
print("SHOPPING BILL".center(44))
print(shop_data.SHOP_NAME.center(44))
print("=" * 44)
print("Bill No: ", bill_no, "Date:", today)
print("Customer:", customer)
print("="*44)
print(name1,"\t", price1, "X", qty1, "=", total1)
print(name2,"\t", price2, "X", qty2, "=", total2)
print(name3,"\t", price3, "X", qty3, "=", total3)
print("="*44)
print("Subtotal: ", subtotal)
print("GST " + str(shop_data.GST_RATE) + "%  :", round(gst, 2))
print("Final Bill: ", round(final_bill, 2))
print("=" * 44)
print("Items:", items)

engine = pyttsx3.init()
engine.say("Your final bill is " + str(round(final_bill, 2)) + " rupees. Thank you for shopping with us.")
engine.runAndWait()
