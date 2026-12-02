# Barrier-Free Smart Parking CLI

A command-line automation tool simulating a barrier-free parking payment system. Vehicle license plates are linked to encrypted bank cards, enabling automatic entry/exit time tracking and fee deduction without human intervention.

## Project Structure

* `cli.py`: The main command-line interface built using `argparse` to accept terminal arguments (`register`, `enter`, `exit`) and handle errors safely.
* `parking_system.py`: Core logic containing Turkish license plate validation (`re`), SHA-256 card hashing (`hashlib`), JSON storage, and the `SmartParking` class for fee calculation.
* `contributions/`: Folder containing individual contribution logs for team members.

## How to Run

1. **Register a vehicle and link a bank card:**
   ```bash
   python cli.py register --plate 34IST2026 --card 1234567812345678 --balance 200
   ```

2. **Simulate entry camera scan:**
   ```bash
   python cli.py enter --plate 34IST2026
   ```

3. **Simulate exit camera scan and payment:**
   ```bash
   python cli.py exit --plate 34IST2026 --minutes 45
   ```

## Business Rules
* **Grace Period:** First 15 minutes are free.
* **Standard Rate:** 2.0 TL per minute after 15 minutes.
* **Unpaid Debt:** If balance is insufficient at exit, the vehicle exits without blocking traffic, and a debt flag prevents future entries until settled.

**Group:** Cash Compilers  
**Team Members:**  
* OMAR HAMAD (`220911306`)  
* LOAY SALEH (`220901438`)  
