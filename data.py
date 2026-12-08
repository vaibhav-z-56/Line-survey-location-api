# The API returns a FLAT list. The existing location-tree.js builds the
# nested display using parentPath, so do not nest children in this response.

def make_location(location_id, name, level, parent_path):
    return {
        "locationId": location_id,
        "facilityName": name,
        "level": level,
        "parentPath": parent_path,
    }


# Same sample hierarchy as the uploaded mock-amp.js:
# Cargill -> Blair Corn Milling -> Milling -> Mill Line 1 / Packaging Line 3
# Cargill -> Hammond Refinery -> Refining -> Bottling Line 2
# Nucor Steel -> Berkeley Mill -> Steel Production -> Caster Line / Roll Stand 4
# Refresco -> Nuits -> Packaging -> PET Line 2 / Can Line 1

GENERAL_LOCATIONS = [
    make_location("ENT-100", "Cargill", "enterprise", ""),
    make_location("SITE-110", "Blair Corn Milling", "site", "Cargill"),
    make_location("AREA-111", "Milling", "area", "Cargill>Blair Corn Milling"),
    make_location("SYS-112", "Mill Line 1", "system", "Cargill>Blair Corn Milling>Milling"),
    make_location("SYS-113", "Packaging Line 3", "system", "Cargill>Blair Corn Milling>Milling"),

    make_location("SITE-120", "Hammond Refinery", "site", "Cargill"),
    make_location("AREA-121", "Refining", "area", "Cargill>Hammond Refinery"),
    make_location("SYS-122", "Bottling Line 2", "system", "Cargill>Hammond Refinery>Refining"),

    make_location("ENT-200", "Nucor Steel", "enterprise", ""),
    make_location("SITE-210", "Berkeley Mill", "site", "Nucor Steel"),
    make_location("AREA-211", "Steel Production", "area", "Nucor Steel>Berkeley Mill"),
    make_location("SYS-212", "Caster Line", "system", "Nucor Steel>Berkeley Mill>Steel Production"),
    make_location("SYS-213", "Roll Stand 4", "system", "Nucor Steel>Berkeley Mill>Steel Production"),

    make_location("ENT-300", "Refresco", "enterprise", ""),
    make_location("SITE-310", "Nuits", "site", "Refresco"),
    make_location("AREA-311", "Packaging", "area", "Refresco>Nuits"),
    make_location("SYS-312", "PET Line 2", "system", "Refresco>Nuits>Packaging"),
    make_location("SYS-313", "Can Line 1", "system", "Refresco>Nuits>Packaging"),
]


def locations_for(*location_ids):
    allowed = set(location_ids)
    return [item for item in GENERAL_LOCATIONS if item["locationId"] in allowed]


# Manually assign location IDs to demo users here.
# Change these IDs and assignments to demonstrate different user views.
USER_LOCATIONS = {
    # Demo user 1001 can see only Cargill locations.
    "1001": locations_for(
        "ENT-100", "SITE-110", "AREA-111", "SYS-112", "SYS-113",
        "SITE-120", "AREA-121", "SYS-122",
    ),

    # Demo user 1002 can see only Nucor Steel.
    "1002": locations_for(
        "ENT-200", "SITE-210", "AREA-211", "SYS-212", "SYS-213",
    ),

    # Demo user 1003 can see only Refresco.
    "1003": locations_for(
        "ENT-300", "SITE-310", "AREA-311", "SYS-312", "SYS-313",
    ),
}
