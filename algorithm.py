# Standard imports
import collections


names = {
    1.00: "Silver-dollar",
    0.50: "Half-dollar",
    0.25: "Quarter",
    0.10: "Dime",
    0.05: "Nickel",
    0.01: "Penny",
}


def calculate_change(amount=0.00):
    """
    Takes in any amount and converts it to its change equivalent

    :param amount: Amount of money to convert to change
    :type amount: float
    :returns: Minimum coin required to create change
    :rtype: dict
    """
    results = collections.OrderedDict(
        ((1.00, 0), (0.50, 0), (0.25, 0), (0.10, 0), (0.05, 0), (0.01, 0))
    )

    for value in results.keys():
        results[value] = int(amount / value)
        # Because floating point percision loves to float off, Stay on target!
        amount = round(amount % value, 2)

    return results
