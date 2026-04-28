from helper.config import get_settings
import os 
import random
import string

class BaseController:

    def __init__(self):
        self.settings = get_settings()
        self.base_dir = os.path.dirname(os.path.dirname(__file__)) #يجيب لي المسار حق البيس كنترولر والدايركتور حق لبمشروع
        self.file_dir = os.path.join( 
              self.base_dir,
              "assets/files"


        )#هذا يعرف ويربط بالملف اللي عندي فيه فايلات المسار ويطلع لك على حسب اوبيرتنق سستيم عندك

    def generate_random_string(self, length: int = 12):
        return ''.join(
            random.choices(
                string.ascii_lowercase + string.digits,
                k=length
            )
        )