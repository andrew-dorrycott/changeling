# Standard imports
import collections


def calculate_change(amount=0.00, currency=None):
    """
    Takes in any amount and converts it to its change equivalent

    :param amount: Amount of money to convert to change
    :type amount: float or int
    :param currency: Currency & its values selected
    :type currency: dict
    :returns: Minimum coin required to create change
    :rtype: collections.OrderedDict
    """
    results = collections.OrderedDict()

    if currency is None:
        return results

    # Cannot make change of negative (debt) unless the bank makes a loan
    if amount < 0:
        amount = 0

    coin = currency.get("coins", {})
    for value, name in coin.items():
        results[name] = int(amount / value)
        # Because floating point percision loves to float, Stay on target!
        amount = round(amount % value, 2)

    return results
