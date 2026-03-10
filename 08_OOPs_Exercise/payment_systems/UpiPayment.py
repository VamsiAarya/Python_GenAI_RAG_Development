from payment_systems.Payment import Payment

class UpiPayment(Payment):

    upi_vault = {
    "alice@okicici": 1234,
    "bob@paytm": 9876,
    "charlie@ybl": 5544,
    "rahul.12@okaxis": 1122
}
    
    upi_balances = {
    "alice@okicici": 50250.50,
    "bob@paytm": 12000.00,
    "charlie@ybl": 45000,
    "rahul.12@okaxis": 80010.25
}

    def __init__(self, amount, upiID, upiPin):
        super().__init__()
        self.amount = amount
        self.upiId = upiID
        self.upiPin = upiPin

    @property
    def amount(self):
        return self._amount
    
    @property
    def upiId(self):
        return self._upiId
    
    @property
    def upiPin(self):
        return self._upiPin
    
    @amount.setter
    def amount(self, value):
        if(value > 0 and value < 100000):
            self._amount = value
        else:
            raise ValueError("Amount should be in the range of 1 to 1 Lakh per day")
        
    @upiId.setter
    def upiId(self, val):
        if('@' in val):
            self._upiId = val
        else:
            raise ValueError("Invalid UPI Id, Please re enter..")

    @upiPin.setter
    def upiPin(self, val):
        if (len(val) >=4 and len(val) <=6):
            self._upiPin = int(val)
        else:
            raise ValueError("Invalid PIN entered")

    def pay(self):
        if self.payment_status != "INITIATED":
            raise Exception("Transaction already processed")

        if self.upiId not in self.upi_vault:
            self._mark_failure("Invalid UPI ID", None)
            raise ValueError("Invalid UPI ID")

        previous_balance = self.upi_balances[self.upiId]

        if self.upi_vault[self.upiId] == self.upiPin:
            print("Id and pin matched..starting the transaction")


            if previous_balance < self.amount:
                self._mark_failure("Insufficient funds", previous_balance)
                raise ValueError("Insufficient Balance, can't proceed with transaction.. Declined !")
            
            else: 
                final_balance = previous_balance - self.amount
                print(f"Transaction completed for {self.upiId}, Previous Balance: {previous_balance}, Current Balance: {final_balance}")
                self.upi_balances[self.upiId] = final_balance
                print("Account balance updated !")
                self._mark_success(final_balance)
        else:
            self._mark_failure("Wrong UPI Pin", previous_balance)
            print("Pin doesn't match, Transaction declined")


    def _payment_specific_details(self):
        specific_details = {
            "amount" : self.amount,
            "upiId" : self.upiId,
        }

        if self.payment_status == "FAILED":
            specific_details.update({"failure_reason" : self.failure_reason})

        return specific_details