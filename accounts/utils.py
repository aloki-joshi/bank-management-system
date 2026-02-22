import random

def generate_account_number(bank_code):
    """
    Example output:
    HDFC-83472945
    BOB-83472945
    """
    return f"{bank_code}-{random.randint(10000000, 99999999)}"
