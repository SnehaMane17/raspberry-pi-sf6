import random
import datetime

def get_gas_level():
    """
    Returns gas level data.
    For now, returns dummy data.
    Later, replace this with real sensor code.
    """
    # Dummy data
    gas_level = round(random.uniform(10, 50), 2)
    timestamp = datetime.datetime.now().isoformat()
    return {"gas_level": gas_level, "timestamp": timestamp}
