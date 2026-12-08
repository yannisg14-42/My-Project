#!/usr/bin/env python3


from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field, ValidationError, model_validator

# [--GLOBAL CONSTANTS--]
HEADER: str = (
    "Alien Contact Log Validation\n"
    "==================================="
)
VALID_CONTACT: str = "Valid contact report:"
INVALID_CONTACT: str = "Expected validation error:"


# [--CODE--]
class ContactType(str, Enum):

    RADIO = "radio"

    VISUAL = "visual"

    PHYSICAL = "physical"

    TELEPATHIC = "telepathic"


class AlienContact(BaseModel):

    contact_id: str = Field(min_length=5, max_length=15)

    location: str = Field(min_length=3, max_length=100)

    contact_type: ContactType

    duration_minutes: int = Field(ge=1, le=1440)

    witness_count: int = Field(ge=1, le=100)

    signal_strength: float = Field(ge=0.0, le=10.0)

    timestamp: datetime

    is_verified: bool = False

    message_received: str | None = Field(None, max_length=500)

    @model_validator(mode='after')
    def rules(self) -> "AlienContact":
        if not self.contact_id.startswith('AC'):
            raise ValueError("ID must start with 'AC'")

        if self.contact_type == ContactType.PHYSICAL and not self.is_verified:
            raise ValueError("Physical contact must be verified")

        if (
            self.contact_type == ContactType.TELEPATHIC
            and self.witness_count < 3
        ):
            raise ValueError(
                "Telepathic contact requires at least 3 witnesses"
            )

        if self.signal_strength > 7.0 and not self.message_received:
            raise ValueError("Strong signal requires a received message")

        return self


def main() -> None:

    test = AlienContact(
        contact_id="AC_2024_001",
        contact_type=ContactType.RADIO,
        location="Area 51, Nevada",
        signal_strength=8.5,
        duration_minutes=45,
        witness_count=5,
        timestamp=datetime.now(),
        is_verified=False,
        message_received="Greetings from Zeta Reticuli"
    )

    print(HEADER)

    print(VALID_CONTACT)

    contact_id = test.contact_id

    type_of_contact = test.contact_type

    location = test.location

    signal = test.signal_strength

    duration = test.duration_minutes

    witness = test.witness_count

    message = test.message_received

    print(
        f"ID: {contact_id}\n"
        f"Type: {type_of_contact.value}\n"
        f"Location: {location}\n"
        f"Signal: {signal}/10\n"
        f"Duration: {duration} minutes\n"
        f"Witnesses: {witness}\n"
        f"Message: '{message}'"
    )

    print("\n===================================")

    try:
        AlienContact(
            contact_id="AC_2024_001",
            contact_type=ContactType.TELEPATHIC,
            location="Area 51, Nevada",
            signal_strength=8.5,
            duration_minutes=45,
            witness_count=2,
            timestamp=datetime.now(),
            is_verified=False,
            message_received="Greetings from Zeta Reticuli"
        )

    except ValidationError as e:
        print(
            f"{INVALID_CONTACT}\n"
            f"{e.errors()[0]['msg'].replace('Value error, ', '')}"
        )


# [--IMPORT GUARD--]
if __name__ == "__main__":
    main()
