""" Finds when it will be a gigasecond from a time"""
import datetime as dt

def add(moment: dt.datetime) -> dt.datetime:
    """ Returns a gigasecond(10^9 seconds) after a date"""
    gigasecond_later = moment + dt.timedelta(0, 1e9, 0, 0, 0, 0, 0)
    return gigasecond_later
