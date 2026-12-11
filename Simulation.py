from rocketpy import Flight

from environment import create_environment
from motor import create_motor
from rocket import create_rocket

env = create_environment()
motor = create_motor()
rocket = create_rocket(motor)

test_flight = Flight(
    rocket=rocket,
    environment=env,
    rail_length=4,
    inclination=85,
    heading=0,
)

test_flight.info()