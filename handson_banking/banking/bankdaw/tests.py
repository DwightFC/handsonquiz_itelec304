from django.test import TestCase
from .models import Account


class AccountModelTests(TestCase):
	def setUp(self):
		self.acc = Account.objects.create(name='Juan', _balance=1000.0)

	def test_display_info(self):
		self.assertEqual(self.acc.display_info(), 'Account of Juan has balance 1000.0')

	def test_deposit_positive(self):
		result = self.acc.deposit(500)
		self.assertTrue(result)
		self.acc.refresh_from_db()
		self.assertEqual(self.acc.get_balance(), 1500.0)

	def test_deposit_negative(self):
		result = self.acc.deposit(-50)
		self.assertFalse(result)
		self.acc.refresh_from_db()
		self.assertEqual(self.acc.get_balance(), 1000.0)

	def test_withdraw_success(self):
		result = self.acc.withdraw(200)
		self.assertTrue(result)
		self.acc.refresh_from_db()
		self.assertEqual(self.acc.get_balance(), 800.0)

	def test_withdraw_too_much(self):
		result = self.acc.withdraw(2000)
		self.assertFalse(result)
		self.acc.refresh_from_db()
		self.assertEqual(self.acc.get_balance(), 1000.0)

	def test_set_balance_negative(self):
		with self.assertRaises(ValueError):
			self.acc.set_balance(-100)
