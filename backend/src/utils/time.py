from datetime import UTC, date, datetime, timedelta


def today() -> date:
    return datetime.now(UTC).date()


def thirty_days_ago() -> date:
    return today() - timedelta(days=30)