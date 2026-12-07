#!/usr/bin/env python3


from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field, ValidationError, model_validator

# [--GLOBAL CONSTANTS--]
HEADER: str = (
    "Space Mission Crew Validation\n"
    "==================================="
)
VALID_MISSION: str = "Valid mission created:"
INVALID_MISSION: str = "Expected validation error:"


# [--CODE--]
class Rank(str, Enum):

    CADET = "cadet"

    CAPTAIN = "captain"

    COMMANDER = "commander"

    LIEUTENANT = "lieutenant"

    OFFICER = "officer"


class CrewMember(BaseModel):

    member_id: str = Field(min_length=3, max_length=10)

    name: str = Field(min_length=2, max_length=50)

    rank: Rank

    age: int = Field(ge=18, le=80)

    specialization: str = Field(min_length=3, max_length=30)

    years_experience: int = Field(ge=0, le=50)

    is_active: bool = True


class SpaceMission(BaseModel):

    mission_id: str = Field(min_length=5, max_length=15)

    mission_name: str = Field(min_length=3, max_length=100)

    destination: str = Field(min_length=3, max_length=50)

    duration_days: int = Field(ge=1, le=3650)

    crew: list[CrewMember] = Field(min_length=1, max_length=12)

    launch_date: datetime

    mission_status: str = "planned"

    budget_millions: float = Field(ge=1.0, le=10000.0)

    @model_validator(mode='after')
    def rule(self) -> "SpaceMission":
        if not self.mission_id.startswith('M'):
            raise ValueError("ID must start with 'M'")

        rank_check: list[CrewMember] = []

        for member in self.crew:
            if member.rank == Rank.CAPTAIN or member.rank == Rank.COMMANDER:
                rank_check.append(member)

        if not rank_check:
            raise ValueError(
                "Mission must have at least one Commander or Captain"
            )

        experienced_crew: list[CrewMember] = []

        for member in self.crew:
            if member.years_experience >= 5:
                experienced_crew.append(member)

        if (self.duration_days > 365 and not
                len(experienced_crew) >= (len(self.crew) / 2)):
            raise ValueError(
                "Mission must have at least 50% experienced (5+ years) crew"
            )

        for member in self.crew:
            if not member.is_active:
                raise ValueError("All crew members must be active")

        return self


def main() -> None:

    test = SpaceMission(
        mission_name="Mars Colony Establishment",
        mission_id="M2024_MARS",
        destination="Mars",
        duration_days=900,
        budget_millions=2500.0,
        launch_date=datetime.now(),
        crew=[
            CrewMember(
                member_id="S.C",
                name="Sarah Connor",
                rank=Rank.COMMANDER,
                age=30,
                specialization="Mission Command",
                years_experience=5
            ),
            CrewMember(
                member_id="J.S",
                name="John Smith",
                rank=Rank.LIEUTENANT,
                age=25,
                specialization="Navigation",
                years_experience=2
            ),
            CrewMember(
                member_id="A.J",
                name="Alice Johnson",
                rank=Rank.OFFICER,
                age=35,
                specialization="Engineering",
                years_experience=8
            ),
        ]
    )

    print(HEADER)

    print(VALID_MISSION)

    mission_id = test.mission_id

    mission_name = test.mission_name

    destination = test.destination

    duration = test.duration_days

    budget = test.budget_millions

    crew_info = test.crew

    crew_size: int = len(crew_info)

    print(
        f"MISSION: {mission_name}\n"
        f"ID: {mission_id}\n"
        f"Destination: {destination}\n"
        f"Duration: {duration} days\n"
        f"Budget: ${budget}M\n"
        f"Crew size: {crew_size}\n"
        f"Crew members:"
    )

    for info in crew_info:
        print(f"- {info.name} ({info.rank.value}) - {info.specialization}")

    print("\n===================================")

    try:
        SpaceMission(
            mission_name="Mars Colony Establishment",
            mission_id="M2024_MARS",
            destination="Mars",
            duration_days=900,
            budget_millions=2500.0,
            launch_date=datetime.now(),
            crew=[
                CrewMember(
                    member_id="S.C",
                    name="Sarah Connor",
                    rank=Rank.CADET,
                    age=30,
                    specialization="Mission Command",
                    years_experience=5
                ),
                CrewMember(
                    member_id="J.S",
                    name="John Smith",
                    rank=Rank.LIEUTENANT,
                    age=25,
                    specialization="Navigation",
                    years_experience=2
                ),
                CrewMember(
                    member_id="A.J",
                    name="Alice Johnson",
                    rank=Rank.OFFICER,
                    age=35,
                    specialization="Engineering",
                    years_experience=8
                ),
            ]
        )

    except ValidationError as e:
        print(
            f"{INVALID_MISSION}\n"
            f"{e.errors()[0]['msg'].replace('Value error, ', '')}"
        )


# [--IMPORT GUARD--]
if __name__ == "__main__":
    main()
