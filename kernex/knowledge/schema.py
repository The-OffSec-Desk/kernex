# This is KERNEX' KB (Knowledge Base) schema designed using pydantic for data validation. Eventry KB entry is checked against it to insure no data is missing neither is another one added.

# This file is to remain unchanged unless it's of an extrem importance, however the design decision had been considered deligently so no need for it to be changed nor modified. Changing or updating this file while version are already release might result to a general breakdown of the very brain which KERNEX whithout it isn't KERNEX- the AI-Assisted Kernel Exploitation Reasoning System.


from datetime import date
from typing import Literal

import re
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator


class ExploitabilityConditions(BaseModel):
    model_config = ConfigDict(extra="forbid")

    conditions_required: list[str]
    blocking_mitigations: list[str] = []
    complicating_mitigations: list[str] = []


class PatternInfo(BaseModel):
    model_config = ConfigDict(extra="forbid")

    description: str
    abstract_conditions: list[str]
    kernel_components_typically_affected: list[str]


class PrimitiveMapping(BaseModel):
    model_config = ConfigDict(extra="forbid")

    immediate: list[str]
    derived: list[str]
    primitive_chain: list[str]


class GroomingEssentials(BaseModel):
    model_config = ConfigDict(extra="forbid")

    useful_sockets: list[str]
    useful_file_primitives: list[str]
    general_approach: str


class CVEExample(BaseModel):
    model_config = ConfigDict(extra="forbid")

    cve: str
    summary: str
    writeup_url: str | None = None
    outcome: str | None = None


class KBEntry(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str
    version: int  # KERNEX project version this entry was authored under (e.g. 1 for V1)
    created_by: str
    last_updated: date
    vulnerability_class: Literal["UAF", "OVF", "TCF", "RAF"]
    subclass: str
    pattern: PatternInfo
    exploitability: ExploitabilityConditions
    primitives: PrimitiveMapping
    grooming_notes: GroomingEssentials
    canonical_examples: list[CVEExample]

    @field_validator("id")
    @classmethod
    def validate_id_format(cls, v: str) -> str:
        if not re.match(r"^[A-Z]{3}-\d+\.\d{3}$", v):
            raise ValueError(
                f"id '{v}' must match the KB versioning scheme, e.g. 'UAF-1.001'"
            )
        return v

    @model_validator(mode="after")
    def check_version_matches_id(self) -> "KBEntry":
        id_version = int(self.id.split("-")[1].split(".")[0])
        if id_version != self.version:
            raise ValueError(
                f"version field ({self.version}) disagrees with the project version "
                f"embedded in id '{self.id}' ({id_version}) — these must match"
            )
        return self
