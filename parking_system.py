import hashlib
import json
import os
import re
from datetime import datetime

DATA_FILE = "parking_data.json"


def validate_inputs(plate, card=None):
    plate = plate.strip().upper()
    if not re.match(r"^(0[1-9]|[1-7][0-9]|8[01])[A-Z]{1,3}[0-9]{2,4}$", plate):
        raise ValueError(f"Invalid plate format: '{plate}'. Example: 34ABC123")

    if card is not None:
        card = card.strip()
        if not card.isdigit() or len(card) != 16:
            raise ValueError("Card number must be exactly 16 digits.")
    return plate, card


def hash_card(card_number):
    return hashlib.sha256(card_number.encode()).hexdigest()[:16]


def load_data():
    if not os.path.exists(DATA_FILE):
        return {"vehicles": {}, "active_sessions": {}}
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


class SmartParking:

    def register_vehicle(self, plate, card, balance):
        plate, card = validate_inputs(plate, card)
        if balance < 0:
            raise ValueError("Balance cannot be negative.")

        data = load_data()
        data["vehicles"][plate] = {
            "card_hash": hash_card(card),
            "balance": float(balance),
            "has_debt": False,
        }
        save_data(data)
        return f"Vehicle {plate} registered. Balance: {balance} TL."

    def camera_entry(self, plate):
        plate, _ = validate_inputs(plate)
        data = load_data()

        if plate not in data["vehicles"]:
            raise ValueError(f"Access Denied: Plate {plate} is not registered.")
        if data["vehicles"][plate]["has_debt"]:
            raise ValueError(f"Access Denied: Plate {plate} has unpaid debt!")
        if plate in data["active_sessions"]:
            raise ValueError(f"Alert: Vehicle {plate} is already inside.")

        data["active_sessions"][plate] = datetime.now().isoformat()
        save_data(data)
        return f"[ENTRY] {plate} entered at {datetime.now().strftime('%H:%M:%S')}."

    def camera_exit(self, plate, simulated_minutes=None):
        plate, _ = validate_inputs(plate)
        data = load_data()

        if plate not in data["active_sessions"]:
            raise ValueError(f"Error: Vehicle {plate} has no entry record.")

        entry_time = datetime.fromisoformat(data["active_sessions"].pop(plate))
        exit_time = datetime.now()

        if simulated_minutes is not None:
            if simulated_minutes < 0:
                raise ValueError("Minutes cannot be negative.")
            minutes = simulated_minutes
        else:
            minutes = max(1, int((exit_time - entry_time).total_seconds() / 60))

        fee = 0.0 if minutes <= 15 else round((minutes - 15) * 2.0, 2)

        vehicle = data["vehicles"][plate]
        if vehicle["balance"] >= fee:
            vehicle["balance"] = round(vehicle["balance"] - fee, 2)
            status = f"Paid {fee} TL. Remaining balance: {vehicle['balance']} TL."
        else:
            vehicle["has_debt"] = True
            status = f"Insufficient funds ({fee} TL). Debt recorded!"

        save_data(data)
        return f"[EXIT] {plate} stayed {minutes} mins. {status}"
