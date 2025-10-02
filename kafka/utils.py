import random
from data_model.device_telemetry import DeviceTelemetry
from datetime import datetime

def generate_temperature(min_temp: float = -10.0, max_temp: float = 45.0)-> float:
    """
    This function generate random temperature 

    :param min_temp: Minimum possible temperature.
    :param max_temp: Maximum possible temperature.
    """

    return round(random.uniform(min_temp, max_temp), 2)

def generate_humidity(min_humidity: int = 20, max_humidity: int = 90)-> int:
    """ 
    Generate a random humidity value within a realisitc range.
    
    :param min_humidity: Minimum possible humidity (%).
    :param max_humidity: Maximum possible humidity (%).

    :return int: Random humidity percentage.
    """

    return random.randint(min_humidity, max_humidity)

def generate_noise(min_noise: int = 30, max_noise: int = 120)-> int:
    """
    Generate a random noise level in decibels (db).

    :param min_noise: Minimum noise level in dB.
    :param max_noise: Maximum noise level in dB.

    :return: Random noise level in decibels.
    """

    return random.randint(min_noise, max_noise)


def generate_aqi(min_aqi: int =0, max_aqi: int = 500)-> int:
    """
    Generate a random Air Quality Index (AQI) value.

    :param min_aqi: Minimum AQI value.
    :param max_aqi: Maximum AQI value.

    :return: Random AQI value.
    """

    return random.randint(min_aqi, max_aqi)


def generate_latitude()-> float:
    """
    Generate a random latitude value.

    :return: Latitude between -90.0 and 90.0
    """

    return round(random.uniform(-90.0, 90.0), 6)

def generate_longitude()-> float:
    """
    Generate a random longitude value.

    :return: longitude between -180.0 and 180.0
    """

    return round(random.uniform(-180.0, 180.0), 6)

def generate_random_device_name()-> str:
    """
    Generate a device name.
    
    :return: device name.
    """

    return f"device-{random.randint(0, 100)}"


def generate_data()->DeviceTelemetry:
    """
    Generate random data.

    :return: Device telemetry data.
    """
    
    return DeviceTelemetry(
        device_id=generate_random_device_name(),
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f"),
        lat= generate_latitude(),
        long=generate_longitude(),
        temperature = generate_temperature(),
        humidity = generate_humidity(),
        air_quality_index = generate_aqi(),
        noise_level = generate_noise(),
    )

