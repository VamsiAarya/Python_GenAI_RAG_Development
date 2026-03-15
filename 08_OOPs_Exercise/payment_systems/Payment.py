
from abc import ABC, abstractmethod
import uuid
import time


class Payment(ABC):

    def __init__(self):
        self.transaction_id = uuid.uuid4().hex
        self.payment_status = "INITIATED"
        self.time_of_transaction = time.time()
        self.failure_reason = None
        self.remaining_balance = None

    @abstractmethod
    def pay(self):
        pass


    def generate_receipt(self):
        if self.payment_status == "INITIATED":
            raise Exception("Transaction not processed yet")

        receipt = {
            "transaction_id": self.transaction_id,
            "payment_type": self.__class__.__name__,
            "timestamp": self.time_of_transaction,
            "status": self.payment_status,
            "remaining_balance": self.remaining_balance,
        }

        receipt.update(self._payment_specific_details())

        return receipt

    @abstractmethod
    def _payment_specific_details(self):
        pass
        
    def _mark_success(self, balance):
        self.payment_status = "SUCCESS"
        self.remaining_balance = balance
        self.failure_reason = None

    def _mark_failure(self, reason, balance):
        self.payment_status = "FAILED"
        self.failure_reason = reason
        self.remaining_balance = balance