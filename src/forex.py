import operator
from dataclasses import dataclass
from datetime import date
from functools import reduce

from money import Money
from transaction import Transaction, BuySell, OpenCloseIndicator, AcquisitionType


@dataclass
class ForexLeg:
    activity: str
    amount: Money
    amount_orig: Money


@dataclass
class Forex:
    trade_id: str
    date: date
    legs: list[ForexLeg]

    def get_transactions(self, taxable: bool) -> list[Transaction]:
        currencies = {leg.amount_orig.currency for leg in self.legs}
        currencies.discard("EUR")
        legs_orig = [leg for leg in self.legs if leg.amount_orig.currency != "EUR"]
        legs_eur = [leg for leg in self.legs if leg.amount_orig.currency == "EUR"]
        if len(currencies) == 1:
            # Currency conversion from/to EUR, results in only one transaction
            amount_orig: Money = reduce(operator.add, (leg.amount_orig for leg in legs_orig))
            amount_eur: Money = reduce(operator.add, (leg.amount for leg in legs_eur))
            amount_eur = amount_eur.copy_sign(amount_orig)
            return [
                Transaction(trade_id=self.trade_id,
                            date=self.date,
                            asset=None,
                            activity=", ".join([leg.activity for leg in legs_orig]),
                            buy_sell=BuySell.BUY if amount_orig.is_positive() else BuySell.SELL,
                            open_close=OpenCloseIndicator.OPEN if amount_orig.is_positive() else OpenCloseIndicator.CLOSE,
                            quantity=amount_orig.amount,
                            amount=amount_eur,
                            amount_orig=amount_orig,
                            fx_rate=amount_eur.amount / amount_orig.amount,
                            acquisition=AcquisitionType.GENUINE if taxable else AcquisitionType.NON_GENUINE)
            ]
        else:
            # Currency conversion between two foreign currencies, results in two transactions
            transactions = [
                Transaction(trade_id=self.trade_id,
                            date=self.date,
                            asset=None,
                            activity=leg.activity,
                            buy_sell=BuySell.BUY if leg.amount_orig.is_positive() else BuySell.SELL,
                            open_close=OpenCloseIndicator.OPEN if leg.amount_orig.is_positive() else OpenCloseIndicator.CLOSE,
                            quantity=leg.amount_orig.amount,
                            amount=leg.amount.copy_sign(leg.amount_orig),
                            amount_orig=leg.amount_orig,
                            fx_rate=leg.amount.amount.copy_sign(leg.amount_orig.amount) / leg.amount_orig.amount,
                            acquisition=AcquisitionType.GENUINE if taxable else AcquisitionType.NON_GENUINE)
                for leg in legs_orig
            ]
            # Fees should be charged on the first transaction
            for leg_eur in legs_eur:
                first_transaction = transactions[0]
                first_transaction.amount += leg_eur.amount
                first_transaction.fx_rate = abs(first_transaction.amount.amount / first_transaction.amount_orig.amount)
            return transactions
