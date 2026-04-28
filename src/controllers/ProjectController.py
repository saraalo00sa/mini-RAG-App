from .BaseController import BaseController
from fastapi import UploadFile
from models import ResponseSignal
import os

class ProjectController(BaseController):

    def __int__(self):
        super().__init__()

    def get_project_path(self,project_id:str):
        project__dir = os.path.join(
            self.file_dir,
            project_id

        )
        #هنا لو مو موجود الدايركتري بيسوي انشاء
        if not os.path.exists(project__dir):
            os.makedirs(project__dir)
        return project__dir