
import os


def get_files_info(working_directory, directory="."):
    try:
        #full path for the current working_directory
        full_path= os.path.abspath(working_directory)

        #directory we want to go to, working_dir + provided_dir
        target_dir = os.path.normpath(os.path.join(full_path, directory))


        valid_target_dir = os.path.commonpath([full_path, target_dir]) == full_path
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        all_strings = []
        for file in os.listdir(target_dir):
            full_file_path = os.path.join(target_dir, file)  # add this
            is_directory = os.path.isdir(full_file_path)
            file_size = os.path.getsize(full_file_path)
            file_name =file
            all_strings.append(f'- {file_name}: file_size={file_size}, is_dir={is_directory}') 
        
        return all_strings
    except Exception as e:
            print(f"exception: {e}")
            return f'Error from get_files_info: "{e}"' 


