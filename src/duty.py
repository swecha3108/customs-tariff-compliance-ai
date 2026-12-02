def calculate_duty(goods_value, duty_rate_percent, freight=0, insurance=0):
    customs_value = goods_value + freight + insurance   # CIF value
    duty = customs_value * duty_rate_percent / 100
    return {
        "customs_value": round(customs_value, 2),
        "duty": round(duty, 2),
        "total_landed_cost": round(customs_value + duty, 2),
    }

if __name__ == "__main__":
    print(calculate_duty(1000, 16.5, freight=100, insurance=20))