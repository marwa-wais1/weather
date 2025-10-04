import tkinter as tk
from PIL import Image, ImageTk
from tkinter import ttk, PhotoImage, messagebox
from resourceManager import ResourceManager
from processWeatherData import ProcessWeatherData
from processNewsData import ProcessNews
from utils import get_screen_dimensions, get_day_of_week
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import numpy as np


class CircularTextTicker(tk.Frame):
    def __init__(self, parent, text_list, delay=1000, *args, **kwargs):
        super().__init__(parent, *args, **kwargs)
        self.text_list = text_list
        self.delay = delay
        self.index = 0

        self.label = tk.Label(
            self,
            font=(
                "Helvetica",
                24),
            bg=parent.colors['white'],
            fg=parent.colors['black'])
        self.label.pack(fill="x", padx=10, pady=10)

        self.update_text()

    def update_text(self):
        self.label.config(text=self.text_list[self.index][:80])
        self.index = (self.index + 1) % len(self.text_list)
        self.after(self.delay, self.update_text)


class WeatherSearch(tk.Frame):
    """
    A class to represent the weather search frame.

    Attributes:
    -----------
    manager : ResourceManager
        An instance of ResourceManager to handle resource paths.
    width : int
        Width of the frame.
    height : int
        Height of the frame.
    toolbar : tk.Frame
        Frame to hold the search bar and buttons.
    entry : tk.Entry
        Entry widget for user to input location.
    search_button : tk.Button
        Button to trigger weather search.
    current_weather : CurrentWeather
        Instance of CurrentWeather to display current weather information.
    hourly_forecast : HourlyForecast
        Instance of HourlyForecast to display hourly weather forecast.
    sun_times : SunTimes
        Instance of SunTimes to display sunrise and sunset times.

    Methods:
    --------
    create_widgets(screen_width: int, screen_height: int):
        Creates and configures the widgets for the weather search.
    update_weather():
        Updates the weather information based on user input.
    """

    def __init__(self, parent, manager, width, height):
        super().__init__(parent)
        self.manager = manager
        self.width = width
        self.height = height
        self.colors = {
            "primary": "#457b9d",
            "secondary": "#03273c",
            "light": "#f1faee",
            "info": "#a8dadc",
            "dark": "#1d3557",
            "white": "#ec9a9a",
            "black": "#e63946"
        }
        self.create_widgets(self.height)

    def create_widgets(self, screen_height):
        padding = 5
        toolbar_height = int(screen_height * 0.05)
        current_weather_height = int(screen_height * 0.3)
        hourly_forecast_height = int(screen_height * 0.5)
        weekly_weather_height = int(screen_height * 0.2)
        news_offset = (toolbar_height + current_weather_height
                       + hourly_forecast_height + 3 * padding)

        self.toolbar = tk.Frame(
            self,
            bg=self.colors["primary"],
            height=toolbar_height)
        self.toolbar.place(x=0, y=0, relwidth=1, height=toolbar_height)

        entry_height = int(toolbar_height * 0.6)
        entry_width = 20

        self.entry = tk.Entry(
            self.toolbar,
            font=(
                "Helvetica",
                20,
                'bold'),
            width=entry_width,
            fg=self.colors["secondary"])
        self.entry.place(
            relx=0.5,
            rely=0.5,
            anchor="center",
            height=entry_height)

        self.search_button = tk.Button(
            self.toolbar,
            text="Search",
            command=self.update_weather,
            font=(
                "Helvetica",
                14),
            bg=self.colors["info"],
            fg=self.colors["white"])
        self.search_button.place(
            relx=0.5,
            rely=0.5,
            x=entry_width + 200,
            anchor="center")

        self.current_weather = tk.Frame(
            self, bg=self.colors["light"], height=current_weather_height)
        self.current_weather.place(
            x=padding,
            y=toolbar_height +
            padding,
            relwidth=0.8,
            height=current_weather_height -
            padding)

        self.setup_current_weather(self.current_weather)

        self.hourly_forecast = ttk.Notebook(self)
        self.hourly_forecast.place(
            x=padding,
            y=toolbar_height +
            current_weather_height +
            2 *
            padding,
            relwidth=0.8,
            height=hourly_forecast_height -
            padding)

        self.weekly_weather = tk.Frame(
            self,
            bg=self.colors["light"],
            height=weekly_weather_height)
        self.weekly_weather.place(x=2 *
                                  padding +
                                  int(0.8 *
                                      self.width), y=toolbar_height +
                                  padding, relwidth=0.19, height=int(0.8 *
                                                                     self.height))
        ticker = CircularTextTicker(
            self,
            ProcessNews().headlines(),
            delay=5000,
            bg="black")
        ticker.place(
            y=news_offset,
            height=int(
                screen_height -
                news_offset),
            relwidth=1)

    def update_current_weather(self, weather_data):
        self.day = weather_data.get_date()
        day = get_day_of_week(weather_data.get_date())[:3].upper()
        self.time_label.config(text=f"{day}         {weather_data.get_date()}")
        self.city_label.config(
            text=f"{weather_data.get_address().capitalize()}")
        self.temp_label.config(text=f"{weather_data.get_temp()}°C")
        self.feels_like_label.config(text=f"{weather_data.get_feelslike()}°C")
        self.temp_max_label.config(text=f"{weather_data.get_tempmax()}°C")
        self.temp_min_label.config(text=f"{weather_data.get_tempmin()}°C")
        self.wind_gust_label.config(text=f"{weather_data.get_windgust()} km/h")
        self.uv_index_label.config(text=f"{weather_data.get_uvindex()}")
        self.humidity_label.config(text=f"{weather_data.get_humidity()}%")
        self.description_label.config(text=f"{weather_data.get_description()}")
        weather_icon_image = PhotoImage(
            file=self.manager.get_image_path(
                'icons', weather_data.get_icon()))
        self.weather_icon_label.config(image=weather_icon_image)
        self.weather_icon_label.image = weather_icon_image
        icon_path = self.manager.get_image_path('icons', 'location')
        city_icon_image = Image.open(icon_path)
        resized_city_icon_image = city_icon_image.resize(
            (40, 40), Image.LANCZOS)
        city_icon_image_tk = ImageTk.PhotoImage(resized_city_icon_image)
        self.city_icon_label.config(image=city_icon_image_tk)
        self.city_icon_label.image = city_icon_image_tk
        temp_icon_path = self.manager.get_image_path('icons', 'temperature')
        temp_icon_image = Image.open(temp_icon_path)
        resized_temp_icon_image = temp_icon_image.resize(
            (40, 40), Image.LANCZOS)
        temp_icon_image_tk = ImageTk.PhotoImage(resized_temp_icon_image)
        self.temp_icon_label.config(image=temp_icon_image_tk)
        self.temp_icon_label.image = temp_icon_image_tk
        feels_like_icon_path = self.manager.get_image_path(
            'icons', 'feels like')
        feels_like_icon_image = Image.open(feels_like_icon_path)
        resized_feels_like_icon_image = feels_like_icon_image.resize(
            (30, 30), Image.LANCZOS)
        feels_like_icon_image_tk = ImageTk.PhotoImage(
            resized_feels_like_icon_image)
        self.feels_like_icon_label.config(image=feels_like_icon_image_tk)
        self.feels_like_icon_label.image = feels_like_icon_image_tk
        temp_min_icon_path = self.manager.get_image_path('icons', 'min temp')
        temp_min_icon_image = Image.open(temp_min_icon_path)
        resized_temp_min_icon_image = temp_min_icon_image.resize(
            (30, 30), Image.LANCZOS)
        temp_min_icon_image_tk = ImageTk.PhotoImage(
            resized_temp_min_icon_image)
        self.temp_min_icon_label.config(image=temp_min_icon_image_tk)
        self.temp_min_icon_label.image = temp_min_icon_image_tk
        temp_max_icon_path = self.manager.get_image_path('icons', 'max temp')
        temp_max_icon_image = Image.open(temp_max_icon_path)
        resized_temp_max_icon_image = temp_max_icon_image.resize(
            (30, 30), Image.LANCZOS)
        temp_max_icon_image_tk = ImageTk.PhotoImage(
            resized_temp_max_icon_image)
        self.temp_max_icon_label.config(image=temp_max_icon_image_tk)
        self.temp_max_icon_label.image = temp_max_icon_image_tk
        wind_gust_icon_path = self.manager.get_image_path(
            'icons', 'wind speed')
        wind_gust_icon_image = Image.open(wind_gust_icon_path)
        resized_wind_gust_icon_image = wind_gust_icon_image.resize(
            (40, 40), Image.LANCZOS)
        wind_gust_icon_image_tk = ImageTk.PhotoImage(
            resized_wind_gust_icon_image)
        self.wind_gust_icon_label.config(image=wind_gust_icon_image_tk)
        self.wind_gust_icon_label.image = wind_gust_icon_image_tk
        uv_index_icon_path = self.manager.get_image_path('icons', 'uv')
        uv_index_icon_image = Image.open(uv_index_icon_path)
        resized_uv_index_icon_image = uv_index_icon_image.resize(
            (40, 40), Image.LANCZOS)
        uv_index_icon_image_tk = ImageTk.PhotoImage(
            resized_uv_index_icon_image)
        self.uv_index_icon_label.config(image=uv_index_icon_image_tk)
        self.uv_index_icon_label.image = uv_index_icon_image_tk
        humidity_icon_path = self.manager.get_image_path('icons', 'humidity')
        humidity_icon_image = Image.open(humidity_icon_path)
        resized_humidity_icon_image = humidity_icon_image.resize(
            (40, 40), Image.LANCZOS)
        humidity_icon_image_tk = ImageTk.PhotoImage(
            resized_humidity_icon_image)
        self.humidity_icon_label.config(image=humidity_icon_image_tk)
        self.humidity_icon_label.image = humidity_icon_image_tk
        time_icon_path = self.manager.get_image_path('icons', 'calendar')
        time_icon_image = Image.open(time_icon_path)
        resized_time_icon_image = time_icon_image.resize(
            (40, 40), Image.LANCZOS)
        time_icon_image_tk = ImageTk.PhotoImage(resized_time_icon_image)
        self.time_icon_label.config(image=time_icon_image_tk)
        self.time_icon_label.image = time_icon_image_tk

    def update_hourly_weather(self, hourly_data):
        self.hourly_times = []
        self.hourly_temp = []
        self.hourly_feelslike = []
        self.hourly_humidity = []
        self.hourly_rain = []
        self.hourly_rainprob = []
        self.hourly_windspeed = []
        self.hourly_winddir = []
        for hour_data in hourly_data:
            self.hourly_times.append(int(hour_data['time']))
            self.hourly_temp.append(hour_data['temperature'])
            self.hourly_feelslike.append(hour_data['feelslike'])
            self.hourly_humidity.append(hour_data['humidity'])
            self.hourly_rain.append(hour_data['rain'])
            self.hourly_rainprob.append(hour_data['rainprob'])
            self.hourly_windspeed.append(hour_data['windspeed'])
            self.hourly_winddir.append(hour_data['winddir'])

    def update_weather(self):
        city = self.entry.get()
        try:
            weather_data = ProcessWeatherData(city)
            if weather_data.daily_weather is None:
                raise
        except BaseException:
            messagebox.showerror('Error', "Your search was not successful")
            return
        self.update_current_weather(weather_data)
        self.update_hourly_weather(weather_data.get_hourly())
        self.weekly_weather_data = weather_data.get_weekly_weather()
        self.setup_hourly_forecast(self.hourly_forecast)
        self.setup_weekly_weather(self.weekly_weather)

    def setup_current_weather(self, frame):

        time_date_frame = tk.Frame(frame, bg=self.colors["light"])
        time_date_frame.grid(
            row=0, column=0, rowspan=2, columnspan=2, sticky="W", padx=(
                10, 10), pady=(
                10, 2))

        self.time_icon_label = tk.Label(
            time_date_frame, bg=self.colors["light"])
        self.time_icon_label.grid(row=0, column=0, sticky="W", padx=(0, 5))
        self.time_label = tk.Label(
            time_date_frame, font=(
                "Helvetica", 24), bg=self.colors["light"])
        self.time_label.grid(row=0, column=1, sticky="W")

        self.description_label = tk.Label(
            time_date_frame, font=(
                "Helvetica", 12), bg=self.colors["light"])
        self.description_label.grid(
            row=2,
            column=0,
            columnspan=2,
            sticky="W",
            pady=(
                10,
                2))

        city_frame = tk.Frame(frame, bg=self.colors["light"])
        city_frame.grid(
            row=0, column=4, columnspan=3, sticky="W", padx=(
                10, 0), pady=(
                10, 2))

        self.city_icon_label = tk.Label(city_frame, bg=self.colors["light"])
        self.city_icon_label.pack(side="left", padx=(0, 20))

        self.city_label = tk.Label(city_frame, font=(
            "Helvetica", 40), bg=self.colors["light"])
        self.city_label.pack(side="left", padx=(20, 20))
        self.weather_icon_label = tk.Label(city_frame, bg=self.colors["light"])
        self.weather_icon_label.pack(side='left')

        temperature_frame = tk.Frame(frame, bg=self.colors["light"])
        temperature_frame.grid(
            row=1, column=4, columnspan=3, sticky="W", padx=(
                10, 0), pady=(
                10, 2))

        self.temp_icon_label = tk.Label(
            temperature_frame, bg=self.colors["light"])
        self.temp_icon_label.pack(side="left", padx=(0, 5))

        self.temp_label = tk.Label(
            temperature_frame, font=(
                "Helvetica", 24), bg=self.colors["light"])
        self.temp_label.pack(side="left", padx=(5, 10))

        feels_like_frame = tk.Frame(temperature_frame, bg=self.colors["light"])
        feels_like_frame.pack(fill="x", padx=(10, 0), pady=(10, 2))

        self.feels_like_icon_label = tk.Label(
            feels_like_frame, bg=self.colors["light"])
        self.feels_like_icon_label.pack(side="left", padx=(0, 5))

        self.feels_like_label = tk.Label(
            feels_like_frame, font=(
                "Helvetica", 12), bg=self.colors["light"])
        self.feels_like_label.pack(side="left", padx=(5, 10))

        min_max_frame = tk.Frame(temperature_frame, bg=self.colors["light"])
        min_max_frame.pack(fill="x", padx=(10, 0), pady=(10, 2))

        self.temp_min_icon_label = tk.Label(
            min_max_frame, bg=self.colors["light"])
        self.temp_min_icon_label.pack(side="left", padx=(0, 5))

        self.temp_min_label = tk.Label(
            min_max_frame, font=(
                "Helvetica", 12), bg=self.colors["light"])
        self.temp_min_label.pack(side="left", padx=(5, 10))

        self.temp_max_icon_label = tk.Label(
            min_max_frame, bg=self.colors["light"])
        self.temp_max_icon_label.pack(side="left", padx=(0, 5))

        self.temp_max_label = tk.Label(
            min_max_frame, font=(
                "Helvetica", 12), bg=self.colors["light"])
        self.temp_max_label.pack(side="left", padx=(5, 10))

        additional_details_frame = tk.Frame(frame, bg=self.colors["light"])
        additional_details_frame.grid(
            row=1, column=8, columnspan=4, sticky="W", padx=(
                10, 0), pady=(
                2, 10))

        wind_gust_frame = tk.Frame(
            additional_details_frame,
            bg=self.colors["light"])
        wind_gust_frame.pack(side="bottom", padx=(10, 0), pady=(2, 10))

        self.wind_gust_icon_label = tk.Label(
            wind_gust_frame, bg=self.colors["light"])
        self.wind_gust_icon_label.pack(side="left", padx=(0, 5))

        self.wind_gust_label = tk.Label(
            wind_gust_frame, font=(
                "Helvetica", 24), bg=self.colors["light"])
        self.wind_gust_label.pack(side="left", padx=(5, 10))

        uv_index_frame = tk.Frame(
            additional_details_frame,
            bg=self.colors["light"])
        uv_index_frame.pack(side="bottom", padx=(10, 0), pady=(2, 10))

        self.uv_index_icon_label = tk.Label(
            uv_index_frame, bg=self.colors["light"])
        self.uv_index_icon_label.pack(side="left", padx=(0, 5))

        self.uv_index_label = tk.Label(
            uv_index_frame, font=(
                "Helvetica", 24), bg=self.colors["light"])
        self.uv_index_label.pack(side="left", padx=(5, 10))

        humidity_frame = tk.Frame(
            additional_details_frame,
            bg=self.colors["light"])
        humidity_frame.pack(side="bottom", padx=(10, 0), pady=(2, 10))

        self.humidity_icon_label = tk.Label(
            humidity_frame, bg=self.colors["light"])
        self.humidity_icon_label.pack(side="left", padx=(0, 5))

        self.humidity_label = tk.Label(
            humidity_frame, font=(
                "Helvetica", 24), bg=self.colors["light"])
        self.humidity_label.pack(side="left", padx=(5, 10))

    def setup_hourly_forecast(self, notebook):
        for tab in notebook.tabs():
            notebook.forget(tab)
        temperature_frame = ttk.Frame(notebook)
        notebook.add(temperature_frame, text="Temperature")
        self.add_temperature_plot(temperature_frame)

        precipitation_frame = ttk.Frame(notebook)
        notebook.add(precipitation_frame, text="Precipitation")
        self.add_precipitation_plot(precipitation_frame)

        wind_frame = ttk.Frame(notebook)
        notebook.add(wind_frame, text="Wind")
        self.add_wind_plot(wind_frame)

    def add_temperature_plot(self, frame):
        fig, ax1 = plt.subplots()
        ax2 = ax1.twinx()

        hourly_times = [f"{hour:02d}:00" for hour in self.hourly_times]

        ax1.plot(hourly_times, self.hourly_temp, 'g-', label='Temperature')
        ax1.plot(hourly_times, self.hourly_feelslike, 'y-', label='Feels Like')
        ax2.plot(hourly_times, self.hourly_humidity, 'b-', label='Humidity')

        ax1.set_xlabel('Time')
        ax1.set_ylabel('Temperature (°C)', color='g')
        ax1.tick_params(axis='y', labelcolor='g')
        ax2.set_ylabel('Humidity (%)', color='b')
        ax2.tick_params(axis='y', labelcolor='b')

        fig.autofmt_xdate()
        ax1.set_title('Hourly Temperature and Humidity')

        ax1.legend(loc='upper left')
        ax2.legend(loc='upper right')

        canvas = FigureCanvasTkAgg(fig, master=frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    def add_precipitation_plot(self, frame):
        fig, ax1 = plt.subplots()

        bars = ax1.bar(
            self.hourly_times,
            self.hourly_rain,
            color='#1f77b4',
            label='Precipitation (mm)')

        ax1.set_xlabel('Time')
        ax1.set_ylabel('Precipitation (mm)', color='#1f77b4')
        ax1.tick_params(axis='y', labelcolor='#1f77b4')

        ax1.set_title('Hourly Precipitation and Probability')

        ax1.set_xticks(self.hourly_times)
        ax1.set_xticklabels([f"{hour:02d}:00" for hour in self.hourly_times])

        for bar, prob in zip(bars, self.hourly_rainprob):
            height = bar.get_height()
            ax1.text(
                bar.get_x() +
                bar.get_width() /
                2.0,
                height,
                f'{int(prob)}%',
                ha='center',
                va='bottom',
                color=self.colors['black'])

        fig.tight_layout()

        ax1.legend(loc='upper left')

        canvas = FigureCanvasTkAgg(fig, master=frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    def add_wind_plot(self, frame):
        fig, ax = plt.subplots()

        times = [f"{hour:02d}:00" for hour in self.hourly_times]
        x = range(len(self.hourly_times))

        wind_speed = np.array(self.hourly_windspeed)
        wind_dir = np.array(self.hourly_winddir)

        u = -wind_speed * np.sin(np.radians(wind_dir))
        v = -wind_speed * np.cos(np.radians(wind_dir))

        ax.barbs(x, [0] * len(x), u, v, length=6)

        ax.set_xlabel('Time')
        ax.set_xticks(x)
        ax.set_xticklabels(times)
        ax.set_title('Hourly Wind Speed and Direction')
        ax.yaxis.set_visible(False)

        fig.tight_layout()

        canvas = FigureCanvasTkAgg(fig, master=frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    def add_plot_to_frame(self, frame, title):
        fig, ax = plt.subplots()
        ax.set_title(title)
        canvas = FigureCanvasTkAgg(fig, master=frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    def setup_weekly_weather(self, frame):
        for i in range(7):
            day_frame = tk.Frame(frame, bg=self.colors["light"])
            #day_frame.grid(row=i, column=1, padx=5, pady=5, sticky="nsew")
            day_frame.pack(side='bottom', anchor='center', pady=5)
            self.add_weekly_weather(day_frame, i + 1)

    def add_weekly_weather(self, frame, day):
        day_label = tk.Label(
            frame, text=get_day_of_week(
                self.day, day).center(30), font=(
                "Helvetica", 16), bg=self.colors["light"])
        day_label.pack(pady=2, anchor='center')

        temp_frame = tk.Frame(frame, bg=self.colors["light"])
        temp_frame.pack(anchor='center', padx=(10, 0), pady=(2, 2))

        temp_icon_label = tk.Label(temp_frame, bg=self.colors["light"])
        temp_icon_label.pack(side="left", padx=(0, 5))
        temp_icon_path = self.manager.get_image_path('icons', 'temperature')
        temp_icon_image = Image.open(temp_icon_path)
        resized_temp_icon_image = temp_icon_image.resize(
            (24, 24), Image.LANCZOS)
        temp_icon_image_tk = ImageTk.PhotoImage(resized_temp_icon_image)
        temp_icon_label.config(image=temp_icon_image_tk)
        temp_icon_label.image = temp_icon_image_tk

        self.temp_label = tk.Label(temp_frame,
                                   text=self.weekly_weather_data[day - 1]['temp'],
                                   font=("Helvetica",
                                         10),
                                   bg=self.colors["light"])
        self.temp_label.pack(side="left", padx=(5, 10))

        min_max_frame = tk.Frame(frame, bg=self.colors["light"])
        min_max_frame.pack(anchor='center', padx=(10, 0), pady=(2, 2))

        temp_min_icon_label = tk.Label(min_max_frame, bg=self.colors["light"])
        temp_min_icon_label.pack(side="left", padx=(0, 5))
        temp_min_icon_path = self.manager.get_image_path('icons', 'min temp')
        temp_min_icon_image = Image.open(temp_min_icon_path)
        resized_temp_min_icon_image = temp_min_icon_image.resize(
            (24, 24), Image.LANCZOS)
        temp_min_icon_image_tk = ImageTk.PhotoImage(
            resized_temp_min_icon_image)
        temp_min_icon_label.config(image=temp_min_icon_image_tk)
        temp_min_icon_label.image = temp_min_icon_image_tk

        self.temp_min_label = tk.Label(min_max_frame,
                                       text=self.weekly_weather_data[day - 1]['tempmin'],
                                       font=("Helvetica", 10), bg=self.colors["light"])
        self.temp_min_label.pack(side="left", padx=(5, 10))

        temp_max_icon_label = tk.Label(min_max_frame, bg=self.colors["light"])
        temp_max_icon_label.pack(side="left", padx=(0, 5))
        temp_max_icon_path = self.manager.get_image_path('icons', 'max temp')
        temp_max_icon_image = Image.open(temp_max_icon_path)
        resized_temp_max_icon_image = temp_max_icon_image.resize(
            (24, 24), Image.LANCZOS)
        temp_max_icon_image_tk = ImageTk.PhotoImage(
            resized_temp_max_icon_image)
        temp_max_icon_label.config(image=temp_max_icon_image_tk)
        temp_max_icon_label.image = temp_max_icon_image_tk

        self.temp_max_label = tk.Label(min_max_frame,
                                       text=self.weekly_weather_data[day - 1]['temp'],
                                       font=("Helvetica", 10), bg=self.colors["light"])
        self.temp_max_label.pack(side="left", padx=(5, 10))


class WeatherApp(tk.Tk):
    """
    A class to represent the main weather application.

    Attributes:
    -----------
    screen_width : int
        Width of the screen.
    screen_height : int
        Height of the screen.
    manager : ResourceManager
        An instance of ResourceManager to handle resource paths.
    weather_search : WeatherSearch
        An instance of WeatherSearch to search the weather.

    Methods:
    --------
    create_switch_tab_button():
        Creates a button to switch between tabs.
    switch_tab():
        Switches to the next tab in the notebook.
    """

    def __init__(self):
        super().__init__()
        self.title("Weather App")
        self.screen_width, self.screen_height = get_screen_dimensions()
        self.geometry(f"{self.screen_width}x{self.screen_height}")
        self.manager = ResourceManager()
        self.weather_search = WeatherSearch(
            self, self.manager, self.screen_width, self.screen_height)
        self.weather_search.pack(expand=True, fill='both')


if __name__ == "__main__":
    app = WeatherApp()
    app.mainloop()
