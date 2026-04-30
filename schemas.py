from pydantic import BaseModel, ConfigDict
from typing import Optional

class trf_req(BaseModel):
    tit: str
    dsc: Optional[str] = None

class trf_res(BaseModel):
    id: int
    tit: str
    dsc: Optional[str]
    done: bool
    
    model_config = ConfigDict(from_attributes=True)