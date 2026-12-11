from rocketpy import Environment


def create_environment():
    env = Environment(
    date=(2027, 7, 25, 15),
    timezone="Asia/Taipei",
    latitude=22.174839,
    longitude=120.892569,
    elevation=1
    )

    # 設定大氣模型（此處使用內建的標準大氣模型）
    env.set_atmospheric_model(type="standard_atmosphere")
    return env