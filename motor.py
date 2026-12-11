from rocketpy import SolidMotor
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
csv_path = BASE_DIR / "Pioneer-10k_2027.csv"

def create_motor():
    motor = SolidMotor(
    thrust_source=str(csv_path),
    dry_mass=6.3,
    dry_inertia=(0.626, 0.626, 0.016),
    nozzle_radius=22 / 1000,
    throat_radius=11 / 1000,
    grain_number=5,
    grain_density=1702.443,
    grain_outer_radius=47.5 / 1000,
    grain_initial_inner_radius=18.25 / 1000,
    grain_initial_height=175 / 1000,
    grain_separation=0,
    grains_center_of_mass_position=0.504,
    center_of_dry_mass_position=0.490,
    nozzle_position=0,
    burn_time=7.675,  # 這裡改用動態計算出的實際時間
    coordinate_system_orientation="nozzle_to_combustion_chamber",
    )
    return motor