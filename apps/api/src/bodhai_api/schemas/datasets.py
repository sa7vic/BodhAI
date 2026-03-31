from pydantic import BaseModel


class DatasetRef(BaseModel):
    dataset_id: str
    filename: str


class DatasetList(BaseModel):
    items: list[DatasetRef]