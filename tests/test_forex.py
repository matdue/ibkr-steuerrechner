import unittest
from datetime import date
from decimal import Decimal

from forex import Forex, ForexLeg
from money import Money
from testutils import read_report
from transaction import Transaction, OpenCloseIndicator, BuySell, AcquisitionType


class ForexTests(unittest.TestCase):
    def test_sell_eur_buy_usd(self):
        result = read_report("resources/forex/sell_eur_buy_usd.csv")

        self.assertEqual([Transaction(trade_id="7283145",
                                      date=date.fromisoformat("20220512"),
                                      asset=None,
                                      activity="Trading Currency Leg from Forex Trade: -10,000 EUR.USD",
                                      buy_sell=BuySell.BUY,
                                      open_close=OpenCloseIndicator.OPEN,
                                      quantity=Decimal("10371.50"),
                                      amount=Money(Decimal("10003.80452"), "EUR"),
                                      amount_orig=Money(Decimal("10371.5"), "USD"),
                                      fx_rate=Decimal("0.9645475119317360073277732247"))],
                         result._forexes[0].get_transactions(True))

        self.assertEqual(1, len(result._forexes))
        self.assertEqual(Forex("7283145",
                               date.fromisoformat("20220512"),
                               [
                                   ForexLeg("Traded Currency Leg from Forex Trade",
                                            Money(Decimal("-10000"), "EUR"),
                                            Money(Decimal("-10000"), "EUR")),
                                   ForexLeg("Commission from Forex Trade",
                                            Money(Decimal("-3.80452"), "EUR"),
                                            Money(Decimal("-3.80"), "EUR")),
                                   ForexLeg("Trading Currency Leg from Forex Trade: -10,000 EUR.USD",
                                            Money(Decimal("9991.799385"), "EUR"),
                                            Money(Decimal("10371.5"), "USD"))
                               ]), result._forexes[0])
        self.assertEqual(1, len(result._foreign_currency_accounts))
        foreign_currency_bucket = result._foreign_currency_accounts["USD"]
        self.assertEqual(1, len(foreign_currency_bucket.transactions))
        self.assertEqual(Transaction("7283145",
                                     date.fromisoformat("20220512"),
                                     None,
                                     "Trading Currency Leg from Forex Trade: -10,000 EUR.USD",
                                     BuySell.BUY,
                                     OpenCloseIndicator.OPEN,
                                     Decimal("10371.50"),
                                     Money(Decimal("10003.80452"), "EUR"),
                                     Money(Decimal("10371.50"), "USD"),
                                     Decimal("0.9645475119317360073277732247"),
                                     AcquisitionType.GENUINE), foreign_currency_bucket.transactions[0])

    def test_sell_usd_buy_eur(self):
        result = read_report("resources/forex/sell_usd_buy_eur.csv")

        self.assertEqual([Transaction(trade_id="1666665368",
                                      date=date.fromisoformat("20261120"),
                                      asset=None,
                                      activity="Trading Currency Leg from Forex Trade: 2,800 EUR.USD",
                                      buy_sell=BuySell.SELL,
                                      open_close=OpenCloseIndicator.CLOSE,
                                      quantity=Decimal("-3070.34"),
                                      amount=Money(Decimal("-2798.17632"), "EUR"),
                                      amount_orig=Money(Decimal("-3070.34"), "USD"),
                                      fx_rate=Decimal("0.9113571526280477080714188005"))],
                         result._forexes[0].get_transactions(True))

        self.assertEqual(1, len(result._forexes))
        self.assertEqual(Forex("1666665368",
                               date.fromisoformat("20261120"),
                               [
                                   ForexLeg("Traded Currency Leg from Forex Trade",
                                            Money(Decimal("2800"), "EUR"),
                                            Money(Decimal("2800"), "EUR")),
                                   ForexLeg("Commission from Forex Trade",
                                            Money(Decimal("-1.82368"), "EUR"),
                                            Money(Decimal("-1.82"), "EUR")),
                                   ForexLeg("Trading Currency Leg from Forex Trade: 2,800 EUR.USD",
                                            Money(Decimal("-2799.3517916"), "EUR"),
                                            Money(Decimal("-3070.34"), "USD"))
                               ]), result._forexes[0])

    def test_sell_cad_buy_eur(self):
        result = read_report("resources/forex/sell_cad_buy_eur.csv")

        self.assertEqual([Transaction(trade_id="1494414906",
                                      date=date.fromisoformat("20260702"),
                                      asset=None,
                                      activity="Trading Currency Leg from Forex Trade: 1.4104 EUR.CAD",
                                      buy_sell=BuySell.SELL,
                                      open_close=OpenCloseIndicator.CLOSE,
                                      quantity=Decimal("-2.29"),
                                      amount=Money(Decimal("-1.4104"), "EUR"),
                                      amount_orig=Money(Decimal("-2.29"), "CAD"),
                                      fx_rate=Decimal("0.6158951965065502183406113537"))],
                         result._forexes[0].get_transactions(True))

        self.assertEqual(1, len(result._forexes))
        self.assertEqual(Forex("1494414906",
                               date.fromisoformat("20260702"),
                               [
                                   ForexLeg("Traded Currency Leg from Forex Trade",
                                            Money(Decimal("1.4104"), "EUR"),
                                            Money(Decimal("1.41"), "EUR")),
                                   ForexLeg("Trading Currency Leg from Forex Trade: 1.4104 EUR.CAD",
                                            Money(Decimal("-1.408314497"), "EUR"),
                                            Money(Decimal("-2.29"), "CAD"))
                               ]), result._forexes[0])

    def test_sell_usd_buy_hkd(self):
        result = read_report("resources/forex/sell_usd_buy_hkd.csv")

        self.assertEqual([Transaction(trade_id="1624780956",
                                      date=date.fromisoformat("20261021"),
                                      asset=None,
                                      activity="Trading Currency Leg from Forex Trade: -2,073.49 USD.HKD",
                                      buy_sell=BuySell.BUY,
                                      open_close=OpenCloseIndicator.OPEN,
                                      quantity=Decimal("16269.95"),
                                      amount=Money(Decimal("1844.046062499"), "EUR"),
                                      amount_orig=Money(Decimal("16269.95"), "HKD"),
                                      fx_rate=Decimal("0.1133406102968355772451667030")),
                          Transaction(trade_id="1624780956",
                                      date=date.fromisoformat("20261021"),
                                      asset=None,
                                      activity="Traded Currency Leg from Forex Trade",
                                      buy_sell=BuySell.SELL,
                                      open_close=OpenCloseIndicator.CLOSE,
                                      quantity=Decimal("-2073.49"),
                                      amount=Money(Decimal("-1845.8830027"), "EUR"),
                                      amount_orig=Money(Decimal("-2073.49"), "USD"),
                                      fx_rate=Decimal("0.89023"))],
                         result._forexes[0].get_transactions(True))

        self.assertEqual(1, len(result._forexes))
        self.assertEqual(Forex("1624780956",
                               date.fromisoformat("20261021"),
                               [
                                   ForexLeg("Trading Currency Leg from Forex Trade: -2,073.49 USD.HKD",
                                            Money(Decimal("1845.825862499"), "EUR"),
                                            Money(Decimal("16269.95"), "HKD")),
                                   ForexLeg("Commission from Forex Trade",
                                            Money(Decimal("-1.7798"), "EUR"),
                                            Money(Decimal("-1.78"), "EUR")),
                                   ForexLeg("Traded Currency Leg from Forex Trade",
                                            Money(Decimal("-1845.8830027"), "EUR"),
                                            Money(Decimal("-2073.49"), "USD"))
                               ]), result._forexes[0])
