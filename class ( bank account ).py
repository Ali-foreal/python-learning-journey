class bank_account():
    def __init__(self, owner, balance ):
        self.owner = owner
        self.balance = balance
    def variz(self):
        variz = 0 
        mablaq_variz = int(input("mablaq varizi: "))
        if mablaq_variz > 0:
            variz = mablaq_variz
            self.balance += variz
        return variz
    def bardasht(self):
        bardasht = 0
        mablaq_bardasht = int(input("mablaq bardashti: "))
        bardasht = mablaq_bardasht
        if mablaq_bardasht > 0:
            if bardasht > self.balance:
                print("mojoodi kafi nist")
            else:
                
                self.balance -= bardasht
                return bardasht
    def mojoodi(self):
        return f"mojoodi = {self.balance}"

b1 = bank_account("Ali", 100)
b1.variz()
b1.bardasht()
print(b1.mojoodi())