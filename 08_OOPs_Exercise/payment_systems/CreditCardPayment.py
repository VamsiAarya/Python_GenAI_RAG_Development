from payment_systems.Payment  import Payment

class CreditCardPayment(Payment):

    user_credit_cards = {
    "alice@gmail.com": ("4111-1111-1111-1111", "12/28", "123", "Visa"),
    "bob@paytm.com": ("5555-5555-5555-5555", "05/26", "456", "MasterCard"),
    "charlie@ybl.com": ("3782-8224-6310-005", "09/27", "789", "Amex"),
    "rahul@okaxis.com": ("6011-1111-1111-1117", "01/25", "321", "Discover")
}

    acc_balances = {
    "alice@gmail.com": 50250.50,
    "bob@paytm.com": 1200.00,
    "charlie@ybl.com": 45000,
    "rahul@okaxis.com": 80010.25
}
    def __init__(self,email, amount, ccNum, expDate, pin):
        self.emailId = email
        self.amount = amount
        self.ccNumber = ccNum
        self.expiryDate = expDate
        self.cardPin = pin

    @property
    def emailId(self):
        return self._emailId
    
    @property
    def amount(self):
        return self._amount

    @property
    def ccNumber(self):
        return self._ccNumber
    
    @property
    def expiryDate(self):
        return self._expiryDate
    
    @property
    def cardPin(self):
        return self._cardPin
    
    @emailId.setter
    def emailId(self, val):
        if('@' in val):
            self._emailId = val
        else:
            raise ValueError("Invalid email Id, Please re enter..")
        
    @amount.setter    
    def amount(self, value):
        if(value > 0 and value < 200000):
            self._amount = value
        else:
            raise ValueError("Enter amount in range of 1 to 2 Lakh only")
    
    @ccNumber.setter
    def ccNumber(self, value):
        if('-' in value and len(value.split("-"))==4):
            self._ccNumber = value
        else:
            raise ValueError("CC number is not valid, Please Re-Enter..")
        
    
    @expiryDate.setter
    def expiryDate(self, value):
        year = value.split("/")[1]
        month = value.split("/")[0] 
        if( (int(year)>= 10 and int(year )<=100) and (int(month)>=1 and int(month)<=12)):
            self._expiryDate = value
        else:
            raise ValueError(f"Entered expiry date is not valid, Please check. Year: {year}, Month: {month}")


    @cardPin.setter
    def cardPin(self, value):
        if(len(value)==3 and value.isdigit()):
            self._cardPin = value
        else:
            raise ValueError("Enter valid pin..pin should have only 3 digits.")



    def pay(self):
        if(self.emailId in self.user_credit_cards):
            userCC, userExpiry, userPin,cardType = self.user_credit_cards[self.emailId]
            is_userCC_same = (userCC==self.ccNumber)
            is_expDate_same = (userExpiry == self.expiryDate)
            is_userPin_same = (userPin == self.cardPin)

            previous_balance = self.acc_balances[self.emailId]
            if((is_userCC_same and is_expDate_same and is_userPin_same) and (previous_balance >= self.amount)):
                print("All the details matched...proceeding with transaction.")
                current_balance = previous_balance - self.amount
                print(f"Transaction completed, Previous balance: {previous_balance}, Current balance: {current_balance}")
                self.acc_balances[self.emailId] = current_balance
            else:
                print(f"Current account balance : {previous_balance}, tried to pay : {self.amount}.")
                print("Check all the details are valid..")
                raise ValueError (f"CC details matched: {is_userCC_same}, Expiry date matched : {is_expDate_same}, Pin matched: {is_userPin_same}, Balance {'in' if previous_balance < self.amount else ''}sufficient")  
        else:
            raise ValueError("Account doesn't exist cannot proceed with Transaction..!")


        
    

