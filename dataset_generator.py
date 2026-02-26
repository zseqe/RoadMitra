import random
import csv
SAMPLES_PER_DEPARTMENT = 500

DEPARTMENTS = {
    "Road": [],
    "Electricity": [],
    "Water": [],
    "Sanitation": [],
    "Sewerage": [],
    "Traffic": [],
    "Municipal": []
}

ISSUES = {
    "Road": [
        "potholes",
        "broken road",
        "damaged street",
        "uneven surface",
        "road cracks",
        "bad road condition"
    ],

    "Electricity": [
        "power cut",
        "no electricity",
        "street lights not working",
        "voltage fluctuation",
        "transformer issue",
        "frequent power failure"
    ],

    "Water": [
        "water leakage",
        "no water supply",
        "low water pressure",
        "pipe burst",
        "irregular water supply",
        "contaminated water"
    ],

    "Sanitation": [
        "garbage not collected",
        "waste accumulation",
        "trash pile",
        "dirty surroundings",
        "overflowing garbage bin",
        "unclean area"
    ],

    "Sewerage": [
        "sewage overflow",
        "blocked drainage",
        "open manhole",
        "bad sewage smell",
        "drainage water on road",
        "choked sewer line"
    ],

    "Traffic": [
        "traffic congestion",
        "signal not working",
        "illegal parking",
        "accident prone area",
        "no traffic police",
        "frequent traffic jams"
    ],

    "Municipal": [
        "encroachment issue",
        "unauthorized construction",
        "public safety concern",
        "street vendor problem",
        "noise pollution",
        "general civic issue"
    ]
}

LOCATIONS = [
    "near the bus stop",
    "in the market area",
    "outside the school",
    "near my house",
    "on the main road",
    "in residential area",
    "near the hospital",
    "at the junction",
    "in the colony",
    "near the railway station"
]

MODIFIERS = [
    "severe",
    "frequent",
    "major",
    "serious",
    "continuous",
    "ongoing",
    "",
    ""
]

TEMPLATES = [
    "There is {issue} {location}",
    "Residents are facing problems due to {issue} {location}",
    "Complaint regarding {issue} {location}",
    "The area {location} has {issue}",
    "{issue} has been reported {location}",
    "Urgent attention needed for {issue} {location}"
]

SHORT_TEMPLATES = [
    "{issue} {location}",
    "{issue} problem",
    "issue of {issue}",
    "{issue} reported",
    "facing {issue}"
]


def generate_complaint(department):
    issue = random.choice(ISSUES[department])
    location = random.choice(LOCATIONS)
    modifier = random.choice(MODIFIERS)

    issue_text = f"{modifier} {issue}".strip()

    if random.random() < 0.7:
        template = random.choice(TEMPLATES)
        complaint = template.format(
            issue=issue_text,
            location=location
        )
    else:
        template = random.choice(SHORT_TEMPLATES)
        complaint = template.format(
            issue=issue_text,
            location=location
        )

    return complaint


def generate_dataset():
    data = []

    for department in ISSUES.keys():
        for _ in range(SAMPLES_PER_DEPARTMENT):
            complaint = generate_complaint(department)
            data.append((complaint, department))

    return data

def save_to_csv(data, filename="civic_issues.csv"):
    with open(filename, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["complaint", "label"])
        writer.writerows(data)

if __name__ == "__main__":
    dataset = generate_dataset()
    save_to_csv(dataset)
    print("Dataset generated and saved successfully.")