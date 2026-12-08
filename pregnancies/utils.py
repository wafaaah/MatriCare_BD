from datetime import date, timedelta

def calculate_due_date(lmp_date):
    # Standard calendar estimate: 280 days from the first day of LMP.
    return lmp_date + timedelta(days=280)

def calculate_gestational_age(lmp_date, current_date=None):
    current_date = current_date or date.today()
    total_days = (current_date - lmp_date).days
    if total_days < 0:
        raise ValueError('LMP date cannot be in the future.')
    return total_days // 7, total_days % 7
