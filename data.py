import json
from pathlib import Path

# Canonical payload shape from the live location API:
# { isSuccess, message, statusCode, data: [ { locationId, column*, ... } ] }
RESPONSE_PATH = Path(__file__).with_name("response.json")

with RESPONSE_PATH.open(encoding="utf-8") as handle:
    LOCATION_RESPONSE = json.load(handle)

ALL_LOCATIONS = LOCATION_RESPONSE["data"]
LOCATIONS_BY_ID = {item["locationId"]: item for item in ALL_LOCATIONS}


def locations_for(*location_ids):
    return [LOCATIONS_BY_ID[location_id] for location_id in location_ids if location_id in LOCATIONS_BY_ID]


def wrap_locations(locations, message="222"):
    return {
        "isSuccess": True,
        "message": message,
        "statusCode": 200,
        "data": locations,
    }


# Manually assign location IDs to demo users here.
USER_LOCATIONS = {
    # Eagle Materials enterprise / site / system
    "1001": locations_for(4777, 4778, 4779),
    # Magor site + MAC 2 system
    "1002": locations_for(4771, 4772),
    # Pipeline enterprise + site
    "1003": locations_for(4767, 4768),
}
