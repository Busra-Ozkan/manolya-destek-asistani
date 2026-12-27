from typing import Literal

from pydantic import BaseModel, Field, model_validator

Topic = Literal[
    "iade", "degisim", "kusurlu_yanlis_urun", "teslimat", "odeme_kampanya", "diger"
]
Urgency = Literal["dusuk", "orta", "yuksek"]
Rule = Literal["K01", "K02", "K03", "K04", "K05", "K06", "K07", "K08", "K09", "K10"]
Decision = Literal["uygun", "uygun_degil", "bilgi_eksik", "yetkiliye_aktar"]


class Classification(BaseModel):
    topic: list[Topic] = Field(min_length=1)
    urgency: Urgency
    rules: list[Rule] = Field(min_length=1)
    decision: Decision


class FullAnswer(Classification):
    reply: str = Field(min_length=1)


class DraftReply(BaseModel):
    reply: str = Field(min_length=1)


class RuleCheck(BaseModel):
    compliant: bool
    problems: list[str]

    @model_validator(mode="after")
    def mark_problems_as_noncompliant(self):
        if self.problems:
            self.compliant = False
        return self
