from enum import Enum

class ResponseSignal(Enum):
  
   FILE_VALDATEED_SUCCESS="File validete sucessfuly"
   FILE_NOTALLOWED="File type not allowed"
   FILE_SIZE_EXCEEDED="File too large"
   FILE_UPLOAD_SUCCCESS="File success"
   FILE_UPLOAD_FAILED="File upload failed "
   PROSSING_FAILED="Proessing failed"
   PROSSING_SUCCESS="Processing Success"
   NO_FILES_ERROR="not_found_files"
   FILE_ID_ERROR="no_fil_found_with_this_id"

