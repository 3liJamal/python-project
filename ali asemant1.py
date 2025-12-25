# -------------------------------------------
# name : ALI ALJAMAL
# ID : 202110415
# -------------------------------------------
import os
SHIPMENT_FILE = "Ali.txt"
REPORT_FILE = "shipment_report.txt"
def read_shipments():
    if not os.path.exists(SHIPMENT_FILE):
        raise FileNotFoundError(f"{SHIPMENT_FILE} not found.")

    shipments = []

    with open(SHIPMENT_FILE, "r") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            try:
                shipment_id, origin, destination, weight, status = line.split(",")
                shipments.append({
                    "id": shipment_id,
                    "origin": origin,
                    "destination": destination,
                    "weight": float(weight),
                    "status": status
                })
            except ValueError:
                print(f"Skipping invalid line: {line}")

    return shipments


def save_shipments(shipments):
    with open(SHIPMENT_FILE, "w") as file:
        for s in shipments:
            file.write(
                f"{s['id']},{s['origin']},{s['destination']},{s['weight']},{s['status']}\n"
            )

def filter_by_weight(shipments, min_weight):
    return [s for s in shipments if s["weight"] > min_weight]


def filter_by_status(shipments, status):
    return [s for s in shipments if s["status"].lower() == status.lower()]


def update_status(shipments, shipment_id, new_status):
    for s in shipments:
        if s["id"] == shipment_id:
            s["status"] = new_status
            return True
    return False

def generate_report(shipments):
    if not shipments:
        print("No shipment data available.")
        return

    total = len(shipments)
    status_count = {}
    total_weight = 0

    for s in shipments:
        total_weight += s["weight"]
        status_count[s["status"]] = status_count.get(s["status"], 0) + 1

    avg_weight = total_weight / total

    with open(REPORT_FILE, "w") as f:
        f.write("Shipment Report\n")
        f.write("-----------------\n")
        f.write(f"Total Shipments: {total}\n\n")

        f.write("Shipments by Status:\n")
        for status, count in status_count.items():
            f.write(f"- {status}: {count}\n")

        f.write(f"\nAverage Shipment Weight: {avg_weight:.2f}\n")

    print(f"Report generated: {REPORT_FILE}")


def display_shipments(shipments):
    if not shipments:
        print("No records found.")
        return

    for s in shipments:
        print(f"{s['id']},{s['origin']},{s['destination']},{s['weight']},{s['status']}")

def main():
    try:
        shipments = read_shipments()
    except Exception as e:
        print(e)
        return

    while True:
        print("\nLogistics Data Processor")
        print("1. View shipments above weight")
        print("2. View shipments by status")
        print("3. Update shipment status")
        print("4. Generate report")
        print("5. Exit")

        choice = input("> ")

        if choice == "1":
            w = float(input("Weight threshold: "))
            display_shipments(filter_by_weight(shipments, w))

        elif choice == "2":
            s = input("Status: ")
            display_shipments(filter_by_status(shipments, s))

        elif choice == "3":
            sid = input("Shipment ID: ")
            ns = input("New status: ")
            if update_status(shipments, sid, ns):
                save_shipments(shipments)
                print("Status updated.")
            else:
                print("Shipment not found.")

        elif choice == "4":
            generate_report(shipments)

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()