from fastapi import FastAPI, APIRouter, Depends, UploadFile, status
from fastapi.responses import JSONResponse
import os
import aiofiles
from helper.config import get_settings, Settings
from controllers import DataController, ProjectController
from models import ResponseSignal
import logging

logger = logging.getLogger('uvicorn.error')#تلم الايرور

data_router = APIRouter(
    prefix="/api/v1/data",
    tags=["api_v1", "data"],
)


@data_router.post("/upload/{project_id}")
async def upload_data(
    project_id: str,
    file: UploadFile,
    settings: Settings = Depends(get_settings)
):

    data_controller = DataController()

    # 1. validate file
    is_valid, result_signal = data_controller.validate_uploaded_file(file=file)

    if not is_valid:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={"signal": result_signal.value}
        )

    # 2. get project path
    project_dir_path = ProjectController().get_project_path(project_id=project_id)

    # 3. build file path
    file_path, file_id = data_controller.generate_unique_filepath(
        orig_file_name=file.filename,
        project_id=project_id
)

    os.makedirs(project_dir_path, exist_ok=True)

    try:
        # 4. save file
        async with aiofiles.open(file_path, 'wb') as f:
            while True:
                chunk = await file.read(settings.FILE_DEFAULT_CHUNK_SIZE)
                if not chunk:
                    break
                await f.write(chunk)

    except Exception as e:
        logger.error(f"Error while Uploading file: {e}")

        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={
                "signal": ResponseSignal.FILE_UPLOAD_FAILED.value
            }
    )

    # ✅ النجاح يكون هنا (خارج try/except)
    return JSONResponse(
        content={
            "signal": ResponseSignal.FILE_UPLOAD_SUCCCESS.value,
            "file_id": file_id
        }
)