"""Time online from half-open sessions, in minutes."""


def online_minutes(sessions):
    return sum(end - start for start, end in sessions)
