from pydantic import BaseModel, Field, ValidationError, model_validator
from datetime import datetime
from enum import Enum
from typing import List


class Rank(Enum):
    CADET = "cadet"
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(..., min_length=3, max_length=10)
    name: str = Field(..., min_length=2, max_length=50)
    rank: Rank
    age: int = Field(..., ge=18, le=80)
    specialization: str = Field(..., min_length=3, max_length=30)
    years_experience: int = Field(..., ge=0, le=50)
    is_active: bool = True


class SpaceMission(BaseModel):
    mission_id: str = Field(..., min_length=5, max_length=15)
    mission_name: str = Field(..., min_length=3, max_length=100)
    destination: str = Field(..., min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(..., ge=1, le=3650)
    crew: List[CrewMember] = Field(..., min_length=1, max_length=12)
    mission_status: str = "planned"
    budget_millions: float = Field(..., ge=1.0, le=10000.0)

    @model_validator(mode="after")
    def validate_mission_rules(self) -> "SpaceMission":
        valid = False
        if not self.mission_id.startswith("M"):
            raise ValueError("Mission ID must start with 'M'")
        for crew_member in self.crew:
            if (crew_member.rank == Rank.COMMANDER or
               crew_member.rank == Rank.CAPTAIN):
                valid = True
        if not valid:
            raise ValueError("Mission must have at least "
                             "one Commander or Captain")
        if self.duration_days > 365:
            count = 0
            for crew_member in self.crew:
                if crew_member.years_experience >= 5:
                    count += 1
            prcent = count / len(self.crew)
            if not prcent >= 0.5:
                raise ValueError("Long missions require at "
                                 "least 50% experienced crew")
        for crew_member in self.crew:
            if crew_member.is_active is False:
                raise ValueError("All crew members must be active")
        return self


def main() -> None:
    print("Space Mission Crew Validation")
    print("=========================================")
    print("Valid mission created:")
    mission = SpaceMission(
                        mission_id="M2024_MARS",
                        mission_name="Mars Colony Establishment",
                        destination="Mars",
                        launch_date=datetime.now(),
                        duration_days=900,
                        budget_millions=2500.0,
                        crew=[CrewMember(
                                       member_id="AC001",
                                       name="Sarah Connor",
                                       rank=Rank.COMMANDER,
                                       age=25,
                                       specialization="Mission Command",
                                       years_experience=10
                                       ),
                              CrewMember(
                                       member_id="AC002",
                                       name="John Smith",
                                       rank=Rank.LIEUTENANT,
                                       age=30,
                                       specialization="Navigation",
                                       years_experience=8
                                       ),
                              CrewMember(
                                       member_id="AC003",
                                       name="Alice Johnson",
                                       rank=Rank.OFFICER,
                                       age=28,
                                       specialization="Engineering",
                                       years_experience=15
                              )
                              ]
                        )
    print(f"Mission: {mission.mission_name}")
    print(f"ID: {mission.mission_id}")
    print(f"Destination: {mission.destination}")
    print(f"Duration: {mission.duration_days} days")
    print(f"Budget: ${mission.budget_millions}M")
    print(f"Crew size: {len(mission.crew)}")
    print("Crew members:")
    for crew_member in mission.crew:
        print(f"- {crew_member.name} ({crew_member.rank.value}) "
              f"- {crew_member.specialization}")
    print()
    print("=========================================")
    print("Expected validation error:")
    try:
        mission_2 = SpaceMission(
                            mission_id="M2024_MARS",
                            mission_name="Mars Colony Establishment",
                            destination="Mars",
                            launch_date=datetime.now(),
                            duration_days=900,
                            budget_millions=2500.0,
                            crew=[CrewMember(
                                        member_id="AC001",
                                        name="Sarah Connor",
                                        rank=Rank.CADET,
                                        age=25,
                                        specialization="Mission Command",
                                        years_experience=10
                                        ),
                                  CrewMember(
                                        member_id="AC002",
                                        name="John Smith",
                                        rank=Rank.LIEUTENANT,
                                        age=30,
                                        specialization="Navigation",
                                        years_experience=8
                                        ),
                                  CrewMember(
                                        member_id="AC003",
                                        name="Alice Johnson",
                                        rank=Rank.OFFICER,
                                        age=28,
                                        specialization="Engineering",
                                        years_experience=15
                                )
                                ]
                            )
        print(mission_2)
    except ValidationError as er:
        for error in er.errors():
            if "ctx" in error:
                print(error["ctx"]["error"])
            else:
                print(error["msg"])


if __name__ == "__main__":
    main()
