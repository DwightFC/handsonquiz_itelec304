from django.db import models


class Account(models.Model):
	name = models.CharField(max_length=255)
	_balance = models.FloatField(default=0.0)

	def __str__(self):
		return f"Account({self.name})"

	def display_info(self):
		return f"Account of {self.name} has balance {self._balance}"

	def deposit(self, amount):
		if amount > 0:
			self._balance = float(self._balance) + float(amount)
			self.save(update_fields=['_balance'])
			return True
		return False

	def withdraw(self, amount):
		if amount <= self._balance and amount >= 0:
			self._balance = float(self._balance) - float(amount)
			self.save(update_fields=['_balance'])
			return True
		return False

	def get_balance(self):
		return self._balance

	def set_balance(self, amount):
		if amount < 0:
			raise ValueError('Balance cannot be negative')
		self._balance = float(amount)
		self.save(update_fields=['_balance'])
