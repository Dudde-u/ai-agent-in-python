from dotenv import load_dotenv
import os

MAX_CHARS = 10000

def get_file_content(working_directory, file_path):
    
    try:
        #full path for the current working_directory
        full_path= os.path.abspath(working_directory)

        #directory we want to go to, working_dir + provided_dir
        target_file = os.path.normpath(os.path.join(full_path, file_path))

        print(f"target file: {target_file}, given file_path: {file_path}")

        valid_target_file= os.path.commonpath([full_path, target_file]) == full_path
        if not valid_target_file:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'
         
        file_content_string = ""
        with open(target_file, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            if f.read(1):
               file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

        return file_content_string
    except Exception as e:
            print(f"exception: {e}")
            return f'Error from get_files_info: "{e}"' 
