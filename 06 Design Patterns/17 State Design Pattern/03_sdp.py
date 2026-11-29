
from abc import ABC, abstractmethod


class VendingMachineState(ABC):
    @abstractmethod
    def insert_coin(self, coins):
        pass

    @abstractmethod
    def select_item(self, item):
        pass

    @abstractmethod
    def dispense(self):
        pass

    @abstractmethod
    def return_coin(self, coins):
        pass

    @abstractmethod
    def refill(self):
        pass


class NoCoinState(VendingMachineState):
    def __init__(self):
        self.coins = 0

    def insert_coin(self, coins):
        if coins <= 0:
            print("Invalid coin amount")
            return self

        self.coins += coins
        print("Coins inserted successfully")
        print("You can insert more coins or select items")
        return HasCoinState(self.coins)

    def select_item(self, item):
        print("Select item operation not applicable")
        return self

    def dispense(self):
        print("Dispense operation not applicable")
        return self

    def return_coin(self, coins):
        print("No coins available to return")
        return self

    def refill(self):
        print("Refill performed successfully")
        return self


class HasCoinState(VendingMachineState):
    def __init__(self, coins):
        self.coins = coins

    def insert_coin(self, coins):
        if coins <= 0:
            print("Invalid coin amount")
            return self

        print(f"Existing coins: {self.coins}")
        self.coins += coins
        print(f"New total coins: {self.coins}")
        return self

    def select_item(self, item):
        print(f"You have selected item: {item}")
        return DispenseState(self.coins)

    def dispense(self):
        print("Dispense operation not applicable")
        return self

    def return_coin(self, coins):
        if coins <= 0 or coins > self.coins:
            print("Invalid refund amount")
            return self

        self.coins -= coins
        print(f"Coins returned: {coins}")
        print(f"Coins pending: {self.coins}")

        if self.coins == 0:
            return NoCoinState()
        else:
            return self

    def refill(self):
        print("Refill performed successfully")
        return self


class DispenseState(VendingMachineState):
    def __init__(self, coins):
        self.coins = coins

    def insert_coin(self, coins):
        print("Insert coin operation not applicable")
        return self

    def select_item(self, item):
        print("Select item operation not applicable")
        return self

    def dispense(self):
        print("YOUR ITEM IS DISPENSED IN DISPENSER")

        # Here there will be logic where we will check what is the price of the item
        # If price is equal to item we will dispense the item and return NoCoinState
        # If price is less than item balance then we will display a message to add more coins and return self
        # If balance is more than item price then we will dispense the item and return remaining coins
        # Also we will check if items are finished then we will return SoldOutState

        return NoCoinState()

    def return_coin(self, coins):
        if coins <= 0 or coins > self.coins:
            print("Invalid refund amount")
            return self

        self.coins -= coins
        print(f"Coins returned: {coins}")
        print(f"Coins pending: {self.coins}")

        if self.coins == 0:
            return NoCoinState()
        else:
            return self

    def refill(self):
        print("Refill performed successfully")
        return self


class SoldOutState(VendingMachineState):

    def insert_coin(self, coins):
        print("Operation not applicable")
        return self

    def select_item(self, item):
        print("Operation not applicable")
        return self

    def dispense(self):
        print("Operation not applicable")
        return self

    def return_coin(self, coins):
        print("Operation not applicable")
        return self

    def refill(self):
        print("Refill performed successfully")
        return NoCoinState()


class VendingMachine:
    def __init__(self):
        self.state = NoCoinState()

    def insert_coin(self, coins):
        self.state = self.state.insert_coin(coins)

    def select_item(self, item):
        self.state = self.state.select_item(item)

    def dispense(self):
        self.state = self.state.dispense()

    def return_coin(self, coins):
        self.state = self.state.return_coin(coins)

    def refill(self):
        self.state = self.state.refill()



# Client Code

# Object creation
vending_machine = VendingMachine()

# Test 1: Try selecting an item without inserting coins
print("\n--- Test 1: No Coins ---")
vending_machine.select_item("Coke")
vending_machine.dispense()

# Test 2: Insert coins
print("\n--- Test 2: Insert Coins ---")
vending_machine.insert_coin(10)

# Test 3: Insert additional coins
print("\n--- Test 3: Insert More Coins ---")
vending_machine.insert_coin(5)

# Test 4: Select an item
print("\n--- Test 4: Select Item ---")
vending_machine.select_item("Pepsi")

# Test 5: Dispense the item
print("\n--- Test 5: Dispense Item ---")
vending_machine.dispense()

# Test 6: Try returning coins after dispensing
print("\n--- Test 6: Return Coins ---")
vending_machine.return_coin(5)

# Test 7: Refill the machine
print("\n--- Test 7: Refill ---")
vending_machine.refill()

# Test 8: Insert coins again
print("\n--- Test 8: Insert Coins Again ---")
vending_machine.insert_coin(20)

# Test 9: Return all coins
print("\n--- Test 9: Return Coins ---")
vending_machine.return_coin(20)
