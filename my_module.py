class ticket:
    tick = 100
    def __init__(self,quantity):
        self.quantity = quantity
    def purchase(self,amount):
        if amount <= ticket.tick:
            ticket.tick -= amount
            print(f"you have purchased {amount} tickets and the remaining ticket  is {ticket.tick}")
        else:
            print(f" {amount} exceeds the number of ticket remaining and the remaining ticket is {ticket.tick}")


