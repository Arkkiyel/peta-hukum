from enum import StrEnum 
from pydantic import BaseModel, Field 

class EvidenceStrength(StrEnum):
    """How well the sources support a section.

    strong: supported by the official legal text.
    moderate: supported only by secondary sources, such as journals or news.
    insufficient: no source was read, or the sources conflict.
    """

    STRONG = "strong"
    MODERATE = "moderate"
    INSUFFICIENT = "insufficient"


class Source(BaseModel):
    """A document that supports a section."""

    title: str = Field(description="Name of the document, e.g. 'UU 23/2006'.")
    url: str = Field(description="Address where the document can be opened.")
    is_official: bool = Field(
        description="True if the document comes from an official government site."
    )


class Section(BaseModel):
    """One topic within the answer, written for the reader."""

    title: str = Field(description="Topic of this section, e.g. 'Syarat ganti nama', 'Biaya untuk ganti nama'.")
    content: str = Field(description="Explanation of the topic in simple Indonesian.")
    strength: EvidenceStrength = Field(
        description="How well the sources support this section's content."
    )
    sources: list[Source] = Field(
        description="Documents that support this section. Empty if none were read."
    )


class Answer(BaseModel):
    """The complete answer to one user question."""

    summary: str = Field(description="Direct answer in one to three sentences.")
    sections: list[Section] = Field(
        description="Topics needed to understand the answer, most important first."
    )
    not_found: list[str] = Field(
        description="Information the user needs but that could not be confirmed."
    )
