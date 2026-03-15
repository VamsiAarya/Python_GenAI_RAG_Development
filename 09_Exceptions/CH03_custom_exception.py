import logging

class NaException(Exception):
    def __init__(self, message):
        super().__init__(message)
        self.error_code = -200
    
    def logger(self):
        logger = logging.getLogger("custom_logger")
        logger.error(f"Custom Exception occurred: {self}")



def divide(a,b):
    if b == 0:
        raise NaException("Cannot divide by zero!")
    return a/b

try:
    print(divide(10,2))
    print(divide(10,0))
except NaException as e:
    e.logger()
    