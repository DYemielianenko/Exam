temps = [
{"date":"27 жовтня", "morning":17, "day":22, "evening":18, "status":"дощ"},
{"date":"28 жовтня", "morning":16, "day":18, "evening":16, "status":"сонячно"},
{"date":"29 жовтня", "morning":14, "day":15, "evening":14, "status":"сонячно"},
{"date":"30 жовтня", "morning":15, "day":17, "evening":15, "status":"сонячно"},
{"date":"31 жовтня", "morning":16, "day":17, "evening":15, "status":"дощ"},
{"date":"1 листопада", "morning":19, "day":20, "evening":18, "status":"дощ"},
{"date":"2 листопада", "morning":18, "day":19, "evening":18, "status":"хмарно"},
{"date":"3 листопада", "morning":16, "day":17, "evening":15, "status":"сонячно"},
{"date":"4 листопада", "morning":15, "day":17, "evening":16, "status":"хмарно"},
{"date":"5 листопада", "morning":16, "day":18, "evening":17, "status":"хмарно"},
]

for day in temps:
    day["avg"] = int(round((day["morning"]+day["day"]+day["evening"])/3,0))
    print(day["avg"])
