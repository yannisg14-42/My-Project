#!/usr/bin/env python3


from datetime import datetime

from pydantic import BaseModel, Field, ValidationError

# [--GLOBAL CONSTANTS--]
HEADER: str = (
    "Space Station Data Validation\n"
    "==================================="
)
VALID_STATION: str = "Valid station created:"
INVALID_STATION: str = "Expected validation error:"


# [--CODE--]
class SpaceStation(BaseModel):

    station_id: str = Field(min_length=3, max_length=10)

    name: str = Field(min_length=1, max_length=50)

    crew_size: int = Field(ge=1, le=20)

    power_level: float = Field(ge=0.0, le=100.0)

    oxygen_level: float = Field(ge=0.0, le=100.0)

    last_maintenance: datetime

    is_operational: bool = True

    notes: str | None = Field(None, max_length=200)


def main() -> None:

    test = SpaceStation(
        station_id="AOS",
        name="Aoi Sora",
        crew_size=14,
        power_level=67.7,
        oxygen_level=100.0,
        last_maintenance=datetime.now(),
        is_operational=True,
        notes=None
    )

    print(HEADER)

    print(VALID_STATION)

    station_id = test.station_id

    name = test.name

    crew = test.crew_size

    power = test.power_level

    oxygen = test.oxygen_level

    date = test.last_maintenance

    status_check = test.is_operational

    if status_check:
        status: str = "Operational"

    else:
        status = "Inoperative"

    print(
        f"ID: {station_id}\n"
        f"Name: {name}\n"
        f"Crew: {crew} people\n"
        f"Power: {power}%\n"
        f"Oxygen: {oxygen}%\n"
        f"Maintenance: {date}\n"
        f"Status: {status}"
    )

    print("\n===================================")

    try:
        SpaceStation(
            station_id="AOS",
            name="Aoi Sora",
            crew_size=44,
            power_level=67.7,
            oxygen_level=100.0,
            last_maintenance=datetime.now(),
            is_operational=True,
            notes=None
        )

    except ValidationError as e:
        print(f"{INVALID_STATION}\n{e.errors()[0]['msg']}")


# [--IMPORT GUARD--]
if __name__ == "__main__":
    main()
