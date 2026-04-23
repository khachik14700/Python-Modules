from pydantic import BaseModel, Field, ValidationError
from datetime import datetime
from typing import Optional


class SpaceStation(BaseModel):
    station_id: str = Field(..., min_length=3, max_length=10)
    name: str = Field(..., min_length=1, max_length=50)
    crew_size: int = Field(..., ge=1, le=20)
    power_level: float = Field(..., ge=0.0, le=100.0)
    oxygen_level: float = Field(..., ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = True
    notes: Optional[str] = Field(None, max_length=200)


def main() -> None:
    print("Space Station Data Validation")
    print("========================================")
    space = SpaceStation(
                         station_id="ISS001",
                         name="International Space Station",
                         crew_size=6,
                         power_level=85.5,
                         oxygen_level=92.3,
                         last_maintenance=datetime.now(),
                         is_operational=True
                        )
    print("Valid station created:")
    print(f"ID: {space.station_id}")
    print(f"Name: {space.name}")
    print(f"Crew: {space.crew_size} people")
    print(f"Power: {space.power_level}%")
    print(f"Oxygen: {space.oxygen_level}%")
    if space.is_operational:
        print("Status: Operational")
    else:
        print("Not Operational")
    print()
    print("========================================")
    print("Expected validation error:")
    try:
        space_invalid = SpaceStation(
                        station_id="ISS001",
                        name="International Space Station",
                        crew_size=56,
                        power_level=85.5,
                        oxygen_level=92.3,
                        last_maintenance=datetime.now(),
                        is_operational=True
                    )
        print(space_invalid)
    except ValidationError as er:
        for error in er.errors():
            print(error["msg"])


if __name__ == "__main__":
    main()
