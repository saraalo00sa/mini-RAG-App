
from .BaseController import BaseController
from fastapi import UploadFile
from models import ResponseSignal
from .ProjectController import ProjectController
import os
import re


class DataController(BaseController):

    def __init__(self):
        super(). __init__()
    
    
    def validate_uploaded_file(self, file: UploadFile):
       
        if file.content_type not in self.settings.FILE_ALLOWED_EXTENSIONS:
            return False, ResponseSignal.FILE_NOTALLOWED.value
        
        contents = file.file.read()
        file.file.seek(0)
        
        
        if len(contents) > self.settings.FILE_MAX_SIZE:
            return False, ResponseSignal.FILE_SIZE_EXCEEDED.value
       
        
        return True, ResponseSignal.FILE_UPLOAD_SUCCCESS.value
    

    def  generate_unique_filepath(self,orig_file_name:str,project_id:str):
         random_Key = self.generate_random_string()
         project_path = ProjectController().get_project_path(project_id=project_id)

         cleaned_file_name=self.get_clean_file_name(orig_file_name=orig_file_name)
         new_file_path=os.path.join(
            project_path,
            random_Key+ "_" + cleaned_file_name
                    
          )
         
         while os.path.exists(new_file_path):
                
            random_Key = self.generate_random_string()
            new_file_path=os.path.join(
            project_path,
            random_Key+"_"+cleaned_file_name
                    
          )
            
         return new_file_path,random_Key+"_"+cleaned_file_name
         
    def get_clean_file_name(self, orig_file_name: str):
    
        # إزالة المسافات من البداية والنهاية
        clean_file_name = orig_file_name.strip()

        # استبدال أي شيء غير حروف/أرقام بـ underscore
        clean_file_name = re.sub(r'[^\w.]', '_', clean_file_name)

        # إزالة الـ underscores المتكررة
        clean_file_name = re.sub(r'_+', '_', clean_file_name)

        return clean_file_name