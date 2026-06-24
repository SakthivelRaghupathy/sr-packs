from datetime import datetime


def format_datetime(dt=None):
    if dt is None:
        dt = datetime.now()

    return dt.strftime("%Y-%m-%d %H:%M:%S")


def format_currency(amount):
    return f"${amount:,.2f}"


def title_case(text):
    return text.title()