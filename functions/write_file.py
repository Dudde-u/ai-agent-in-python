import os

def write_file(working_directory, file_path, content):
    try:
        #full path for the current working_directory
        full_path= os.path.abspath(working_directory)

        #directory we want to go to, working_dir + provided_dir
        target_file = os.path.normpath(os.path.join(full_path, file_path))

        valid_target_file= os.path.commonpath([full_path, target_file]) == full_path
        if not valid_target_file:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        os.makedirs(os.path.dirname(target_file), exist_ok=True)
        with open(target_file, "w") as f:
            f.write(content)
         
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
            print(f"exception: {e}")
            return f'Error from get_files_info: "{e}"' 
