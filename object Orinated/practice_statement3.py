              # Create a class Bank Account
               
class bank:   
    account_holder = "AliAhmad"
    initial_balance = 5000
    
    def __init__(self, Deposited, Withdrawn, Remaining_Balance):
        self.__Deposited = Deposited
        self.__Withdrawn = Withdrawn
        self.__Remaining_Balance = Remaining_Balance
        
    def get_deposited(self):
        return f"Deposited : {self.__Deposited}"
    
    def get_Withdrawn(self):
        return f"Withdrawn : {self.__Withdrawn}"
    
    def get_Remaining_Balance(self):
        return f"Remaining_Balance : {self.__Remaining_Balance}"
    
bank_system = bank(2000 , 1000 , 6000)

print(bank_system.account_holder)
print(bank_system.initial_balance)
print(bank_system.get_deposited())
print(bank_system.get_Withdrawn())
print(bank_system.get_Remaining_Balance())


                        # OR
                        
# class Bank:
#     account_holder = "AliAhmad"
#     initial_balance = 5000

#     def __init__(self, deposited, withdrawn):
#         self.__deposited = deposited
#         self.__withdrawn = withdrawn

#     def get_deposited(self):
#         return self.__deposited

#     def get_withdrawn(self):
#         return self.__withdrawn

#     def get_remaining_balance(self):
#         return self.initial_balance + self.__deposited - self.__withdrawn


# bank_system = Bank(2000, 1000)

# print("Account Holder:", bank_system.account_holder)
# print("Initial Balance:", bank_system.initial_balance)
# print("Deposited:", bank_system.get_deposited())
# print("Withdrawn:", bank_system.get_withdrawn())
# print("Remaining Balance:", bank_system.get_remaining_balance())