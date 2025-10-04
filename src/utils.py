import tkinter as tk
import datetime


def get_screen_dimensions():
    """
    Retrieves the width and height of the screen.

    This function initializes a Tkinter root window to determine the screen dimensions,
    then destroys the root window before returning the dimensions.

    Returns:
    --------
    tuple:
        A tuple containing the screen width and heighttfvbin pixels (screen_width, screen_height).
    """
    root = tk.Tk()
    root.update_idletasks()
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    root.destroy()
    return screen_width, screen_height


def get_day_of_week(date_str, days_after=0):
    """
    Takes a date string in the format 'YYYY-MM-DD' and returns the day of the week.
    """
    date_obj = datetime.datetime.strptime(date_str, '%Y-%m-%d')
    new_date = date_obj + datetime.timedelta(days=days_after)
    return new_date.strftime('%A')
