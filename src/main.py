
import pandas as pd

# ==========================================
# ORBITMIND: SATELLITE MISSION SCHEDULING
# ==========================================


# 1. SATELLITE INFORMATION

satellites = [
    {
        "satellite_id": "SAT-01",
        "battery": 90,
        "storage": 80,
        "available_time": 30
    },
    {
        "satellite_id": "SAT-02",
        "battery": 70,
        "storage": 60,
        "available_time": 25
    },
    {
        "satellite_id": "SAT-03",
        "battery": 55,
        "storage": 90,
        "available_time": 20
    }
]


# 2. MISSION REQUESTS

missions = [
    {
        "mission": "Forest Fire Detection",
        "priority": 100,
        "duration": 5,
        "energy": 30,
        "deadline": 10,
        "window_start": 0,
        "window_end": 15
    },
    {
        "mission": "Flood Monitoring",
        "priority": 90,
        "duration": 4,
        "energy": 25,
        "deadline": 12,
        "window_start": 0,
        "window_end": 20
    },
    {
        "mission": "Agriculture Monitoring",
        "priority": 40,
        "duration": 6,
        "energy": 35,
        "deadline": 30,
        "window_start": 10,
        "window_end": 40
    },
    {
        "mission": "Coastal Monitoring",
        "priority": 60,
        "duration": 5,
        "energy": 20,
        "deadline": 20,
        "window_start": 5,
        "window_end": 25
    },
    {
        "mission": "Urban Monitoring",
        "priority": 30,
        "duration": 3,
        "energy": 15,
        "deadline": 25,
        "window_start": 0,
        "window_end": 30
    }
]


# 3. DISPLAY SATELLITE AND MISSION DATA

print("\n========== ORBITMIND ==========")

print("\nSATELLITE FLEET")

satellite_table = pd.DataFrame(satellites)
print(satellite_table.to_string(index=False))

print("\nMISSION REQUESTS")

mission_table = pd.DataFrame(missions)
print(mission_table.to_string(index=False))


# 4. SATELLITE ANALYSIS

print("\n========== SATELLITE ANALYSIS ==========")

highest_battery = max(
    satellites,
    key=lambda satellite: satellite["battery"]
)

lowest_battery = min(
    satellites,
    key=lambda satellite: satellite["battery"]
)

highest_priority = max(
    missions,
    key=lambda mission: mission["priority"]
)

print("Highest battery:", highest_battery["satellite_id"])
print("Lowest battery:", lowest_battery["satellite_id"])
print("Highest priority mission:", highest_priority["mission"])

print("Total satellites:", len(satellites))
print("Total missions:", len(missions))


# 5. GREEDY MISSION SCHEDULER

sorted_missions = sorted(
    missions,
    key=lambda mission: mission["priority"],
    reverse=True
)

satellite_status = []

for satellite in satellites:
    satellite_status.append({
        "satellite_id": satellite["satellite_id"],
        "battery": satellite["battery"],
        "storage": satellite["storage"],
        "available_time": satellite["available_time"],
        "current_time": 0,
        "assigned_missions": []
    })


unscheduled_missions = []


for mission in sorted_missions:

    assigned = False

    for satellite in satellite_status:

        start_time = max(
            satellite["current_time"],
            mission["window_start"]
        )

        finish_time = start_time + mission["duration"]

        if (
            satellite["battery"] >= mission["energy"]
            and finish_time <= satellite["available_time"]
            and finish_time <= mission["window_end"]
            and finish_time <= mission["deadline"]
        ):

            satellite["assigned_missions"].append({
                "mission": mission["mission"],
                "start_time": start_time,
                "finish_time": finish_time,
                "energy": mission["energy"]
            })

            satellite["battery"] -= mission["energy"]

            satellite["available_time"] -= (
                finish_time - satellite["current_time"]
            )

            satellite["current_time"] = finish_time

            assigned = True
            break

    if not assigned:
        unscheduled_missions.append(mission["mission"])


# 6. DISPLAY FINAL SCHEDULE

print("\n========== FINAL MISSION SCHEDULE ==========")

for satellite in satellite_status:

    print("\nSatellite:", satellite["satellite_id"])

    if satellite["assigned_missions"]:

        for task in satellite["assigned_missions"]:

            print(
                task["mission"],
                "| Start:", task["start_time"],
                "| Finish:", task["finish_time"]
            )

    else:
        print("No missions assigned")

    print("Remaining battery:", satellite["battery"])
    print("Remaining time:", satellite["available_time"])


# 7. DISPLAY UNSCHEDULED MISSIONS

print("\n========== UNSCHEDULED MISSIONS ==========")

if unscheduled_missions:

    for mission in unscheduled_missions:
        print("-", mission)

else:
    print("All missions scheduled successfully!")


# 8. SCHEDULING SUMMARY

total_assigned = sum(
    len(satellite["assigned_missions"])
    for satellite in satellite_status
)

print("\n========== ORBITMIND SUMMARY ==========")

print("Total mission requests:", len(missions))
print("Successfully scheduled:", total_assigned)
print("Unscheduled:", len(unscheduled_missions))

completion_rate = (total_assigned / len(missions)) * 100

print("Mission completion rate:", round(completion_rate, 2), "%")

print("\nORBITMIND EXECUTION COMPLETED!")

# ==========================================
# 9. SATELLITE FAILURE SIMULATION
# ==========================================

print("\n========== SATELLITE FAILURE SIMULATION ==========")

failed_satellite = "SAT-01"

print("ALERT! Satellite failure detected:", failed_satellite)

# Remove the failed satellite
available_satellites = [
    satellite for satellite in satellites
    if satellite["satellite_id"] != failed_satellite
]

print("Remaining operational satellites:")

for satellite in available_satellites:
    print("-", satellite["satellite_id"])


# ==========================================
# 10. AUTOMATIC MISSION RESCHEDULING
# ==========================================

print("\n========== AUTOMATIC RESCHEDULING ==========")

# Rebuild the schedule using operational satellites
rescheduled_fleet = []

for satellite in available_satellites:
    rescheduled_fleet.append({
        "satellite_id": satellite["satellite_id"],
        "battery": satellite["battery"],
        "available_time": satellite["available_time"],
        "current_time": 0,
        "assigned_missions": []
    })

rescheduled_missions = sorted(
    missions,
    key=lambda mission: mission["priority"],
    reverse=True
)

rescheduled_unassigned = []

for mission in rescheduled_missions:

    assigned = False

    for satellite in rescheduled_fleet:

        start_time = max(
            satellite["current_time"],
            mission["window_start"]
        )

        finish_time = start_time + mission["duration"]

        if (
            satellite["battery"] >= mission["energy"]
            and finish_time <= satellite["available_time"]
            and finish_time <= mission["window_end"]
            and finish_time <= mission["deadline"]
        ):

            satellite["assigned_missions"].append(
                mission["mission"]
            )

            satellite["battery"] -= mission["energy"]

            satellite["available_time"] -= (
                finish_time - satellite["current_time"]
            )

            satellite["current_time"] = finish_time

            assigned = True
            break

    if not assigned:
        rescheduled_unassigned.append(mission["mission"])


# ==========================================
# 11. DISPLAY NEW SCHEDULE
# ==========================================

print("\n========== NEW SATELLITE SCHEDULE ==========")

for satellite in rescheduled_fleet:

    print("\nSatellite:", satellite["satellite_id"])
    print("Missions:", satellite["assigned_missions"])
    print("Remaining battery:", satellite["battery"])
    print("Remaining time:", satellite["available_time"])

print("\nMissions that could not be rescheduled:")

for mission in rescheduled_unassigned:
    print("-", mission)

if not rescheduled_unassigned:
    print("All missions successfully rescheduled!")

print("\nORBITMIND FAILURE RECOVERY COMPLETED!")

# ==========================================
# 12. PERFORMANCE EVALUATION
# ==========================================

print("\n========== PERFORMANCE EVALUATION ==========")

# Original schedule metrics
original_assigned = sum(
    len(satellite["assigned_missions"])
    for satellite in satellite_status
)

# Rescheduled metrics
recovery_assigned = sum(
    len(satellite["assigned_missions"])
    for satellite in rescheduled_fleet
)

total_missions = len(missions)

original_rate = (
    original_assigned / total_missions
) * 100

recovery_rate = (
    recovery_assigned / total_missions
) * 100

print("\nORIGINAL SCHEDULE")
print("Missions completed:", original_assigned)
print("Completion rate:", round(original_rate, 2), "%")

print("\nAFTER SATELLITE FAILURE")
print("Missions completed:", recovery_assigned)
print("Completion rate:", round(recovery_rate, 2), "%")

print("\nMISSION LOSS")
print("Missions not rescheduled:", total_missions - recovery_assigned)

print("\nRECOVERY PERFORMANCE")
print(
    "Completion rate reduction:",
    round(original_rate - recovery_rate, 2),
    "%"
)

print("\nORBITMIND EVALUATION COMPLETED!")
