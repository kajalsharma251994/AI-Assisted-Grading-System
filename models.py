from pydantic import BaseModel


class Evaluation(BaseModel):

    score:int

    strengths:list

    missing_points:list

    feedback:str