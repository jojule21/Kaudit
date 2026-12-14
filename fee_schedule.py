"""USD annual planning rates from the December 2026 fee schedule."""
from decimal import Decimal, ROUND_CEILING

LIABILITY = Decimal('200')
UNDERGRAD_DUES = Decimal('45')
LEA = Decimal('2000')
PHILANTHROPY = Decimal('10.34')
PLEDGE = Decimal('45')
PLEDGE_INSURANCE = Decimal('50')
INITIATION = Decimal('150')
CENT = Decimal('0.01')


def annual_fees(brothers, pledges=0, initiates=0):
    for n in (brothers, pledges, initiates):
        if type(n) is not int or n < 0:
            raise ValueError('Counts must be nonnegative whole numbers.')
    return {
        'liability': LIABILITY * brothers,
        'undergraduate_dues': UNDERGRAD_DUES * brothers,
        'education': LEA,
        'philanthropy': PHILANTHROPY * brothers,
        'pledge_fees': PLEDGE * pledges,
        'pledge_insurance': PLEDGE_INSURANCE * pledges,
        'initiation': INITIATION * initiates,
    }


def minimum_dues(total, brothers, installments=1):
    if brothers <= 0 or installments <= 0:
        raise ValueError('Need at least one paying brother and one installment.')
    return (total / (brothers * installments)).quantize(CENT, rounding=ROUND_CEILING)
