from fastapi import APIRouter, UploadFile, File
from bodhai_api.schemas.datasets import DatasetList, DatasetRef
from bodhai_api.services.storage import new_dataset_id, dataset_path
from bodhai_api.services.dataset_service import list_datasets

router = APIRouter()


@router.get("", response_model=DatasetList)
def get_datasets():
    items = [DatasetRef(dataset_id=d, filename=f) for d, f in list_datasets()]
    return DatasetList(items=items)


@router.post("/upload", response_model=DatasetRef)
async def upload_dataset(file: UploadFile = File(...)):
    dataset_id = new_dataset_id()
    out_path = dataset_path(dataset_id, file.filename)

    data = await file.read()
    out_path.write_bytes(data)

    return DatasetRef(dataset_id=dataset_id, filename=file.filename)