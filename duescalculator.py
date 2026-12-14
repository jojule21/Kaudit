"""Run: python3 duescalculator.py. No external packages required."""
from decimal import Decimal, InvalidOperation
from fee_schedule import annual_fees, minimum_dues


def count(prompt, default=None):
    while True:
        try:
            s = input(prompt).strip()
            n = default if not s and default is not None else int(s)
            if n < 0:
                raise ValueError
            return n
        except ValueError:
            print('Enter a nonnegative whole number.')


def money(prompt):
    while True:
        try:
            s = input(prompt).strip().replace('$', '').replace(',', '')
            n = Decimal(s or '0')
            if not n.is_finite() or n < 0:
                raise ValueError
            return n
        except (InvalidOperation, ValueError):
            print('Enter a nonnegative dollar amount.')


def main():
    print('Kappa Sigma | Annual dues planner (USD)')
    print('Use the actual HQ-billable roster. No minimum headcount.\n')
    n = count('HQ-billable brothers: ')
    paying = count('Brothers expected to pay local dues [same as billable]: ', n)
    if paying == 0:
        print('No paying brothers; cannot calculate per-brother dues.')
        return
    pledges = count('Expected new pledges this year [0]: ', 0)
    initiates = count('Expected new initiates this year [0]: ', 0)
    local = money('Other annual chapter costs + reserve (exclude items below) [0]: $')
    other = money('Other HQ charges / unpaid prior balances not in the schedule [0]: $')
    covered = money('Confirmed separate funding for pledge/initiate fees only [0]: $')
    f = annual_fees(n, pledges, initiates)
    recurring = f['liability'] + f['undergraduate_dues'] + f['education']
    periodic = f['pledge_fees'] + f['pledge_insurance'] + f['initiation']
    if covered > periodic:
        print('Separate fee funding cannot exceed periodic fees. Run again.')
        return
    total = recurring + periodic + f['philanthropy'] + local + other - covered
    print('\nANNUAL BREAKDOWN')
    for name, value in f.items():
        print(f"{name.replace('_', ' ').title():25} ${value:,.2f}")
    print(f'Annual recurring HQ fees:  ${recurring:,.2f}')
    print(f'Other chapter costs:       ${local:,.2f}')
    print(f'Other HQ/prior charges:    ${other:,.2f}')
    print(f'Separate fee funding:     -${covered:,.2f}')
    print(f'Total to fund:             ${total:,.2f}')
    print(f'Per paying brother/year:   ${minimum_dues(total, paying):,.2f}')
    print(f'Per semester (2 equal):    ${minimum_dues(total, paying, 2):,.2f}')
    print('Planning estimate only. Verify actual HQ billing dates, roster and LEA terms.')
    print('Philanthropy is a separate annual donation reserve, not HQ dues.')


if __name__ == '__main__':
    main()
