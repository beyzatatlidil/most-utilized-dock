import csv
from datetime import datetime, timedelta

def parse_time(text):
    return datetime.strptime(text, "%H:%M")

def make_slots(day_start_str, day_end_str, delta_min):
    start = parse_time(day_start_str)
    end = parse_time(day_end_str)
    delta = timedelta(minutes=delta_min)

    slots = []
    t = start
    while t <= end:
        slots.append(t)
        t += delta
    return slots

def event_to_slot_indices(t_in, t_out, slots):
    delta = slots[1] - slots[0]
    start = slots[0]

    if t_in < start:
        t_in = start
    if t_out > slots[-1]:
        t_out = slots[-1]

    mins_in = (t_in - start).total_seconds() / 60
    mins_out = (t_out - start).total_seconds() / 60
    slot_len = delta.total_seconds() / 60

    s_idx = int(mins_in // slot_len)
    e_idx = int(mins_out // slot_len)

    if s_idx < 0: s_idx = 0
    if e_idx > len(slots)-1: e_idx = len(slots)-1

    return s_idx, e_idx

def read_events(csv_path):
    events = []
    docks = set()

    with open(csv_path, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            dock_id = int(row["dock_id"])
            t_in = parse_time(row["arrival_time"])
            t_out = parse_time(row["departure_time"])
            events.append((dock_id, t_in, t_out))
            docks.add(dock_id)

    return events, sorted(docks)

def build_matrix(csv_path, day_start="08:00", day_end="12:00", delta_min=30):
    events, docks = read_events(csv_path)
    slots = make_slots(day_start, day_end, delta_min)
    T = len(slots) - 1
    R = len(docks)

    dock_to_row = {dock_id: i for i, dock_id in enumerate(docks)}
    U = [[0]*T for _ in range(R)]

    for dock_id, t_in, t_out in events:
        r = dock_to_row[dock_id]
        s_idx, e_idx = event_to_slot_indices(t_in, t_out, slots)
        for t in range(s_idx, e_idx):
            U[r][t] = 1

    return U, docks, slots
