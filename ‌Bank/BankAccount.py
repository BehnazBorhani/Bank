
class BankAccount:

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    # Getter
    @property
    def balance(self):
        return self._balance

    # Setter
    @balance.setter
    def balance(self, value):
        if value < 0:
            raise ValueError("موجودی نمی‌تواند منفی باشد")
        self._balance = value

    # Deposit
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("مبلغ واریزی باید مثبت باشد")

        self.balance += amount
        print("واریز با موفقیت انجام شد.")

    # Withdraw
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("مبلغ برداشت باید مثبت باشد")

        if amount > self.balance:
            raise ValueError("موجودی کافی نیست")

        self.balance -= amount
        print("برداشت با موفقیت انجام شد.")


# تست برنامه

account = BankAccount("Ali", 5000)

# نمایش موجودی اولیه
print("نام صاحب حساب:", account.owner)
print("موجودی اولیه:", account.balance)

# واریز
account.deposit(2000)
print("موجودی بعد از واریز:", account.balance)

# برداشت
account.withdraw(1000)
print("موجودی بعد از برداشت:", account.balance)

# آزمایش موجودی منفی
account.balance = -500
