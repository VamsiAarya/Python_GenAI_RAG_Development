from payment_systems.UpiPayment import UpiPayment
from payment_systems.CreditCardPayment import CreditCardPayment


UpiPaymentUser1 = UpiPayment(1300, "bob@paytm", "9876" )

UpiPaymentUser1.pay()
print(UpiPaymentUser1.generate_receipt())

# user2Payment = CreditCardPayment("bob@paytm.com", 100, "5555-5555-5555-5555", "05/26", "456")
#
# user2Payment.pay()
#
# user2Payment.generate_receipt()
