from rocketpy import Rocket

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
csv_path = BASE_DIR / "CDcsv_v2.csv"

def create_rocket(motor):
    RTC2027 = Rocket(
    radius=147 / 2000,
    mass=12.671,
    inertia=(5.2457, 5.2457, 0.055),
    power_off_drag=str(csv_path),
    power_on_drag=str(csv_path),
    center_of_mass_without_motor=1.25133,
    coordinate_system_orientation="nose_to_tail"
    )
    RTC2027.add_motor(motor, position=2.578)

    # 加上配件
    RTC2027.add_nose(
        length=0.5, kind="parabolic", position=0
    )
    RTC2027.add_trapezoidal_fins(
        n=4,
        root_chord=0.20,
        tip_chord=0.07,
        span=0.150,
        position=2.3,
        cant_angle=0,
    )
    RTC2027.set_rail_buttons(
        upper_button_position=1.54,
        lower_button_position=2.47,
        angular_position=135,
    )
    RTC2027.add_parachute(
        name="Main",
        cd_s=3.105,
        trigger=300,
        sampling_rate=105,
        lag=1
    )
    RTC2027.add_parachute(
        name="Drogue",
        cd_s=0.42,
        trigger="apogee",
        sampling_rate=105,
        lag=1
    )


    return RTC2027