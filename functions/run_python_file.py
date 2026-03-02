import os
import subprocess
def run_python_file(working_directory, file_path, args=None):
    try:
        #full path for the current working_directory
        full_path= os.path.abspath(working_directory)

        #directory we want to go to, working_dir + provided_dir
        target_file = os.path.normpath(os.path.join(full_path, file_path))

        print(f"target file: {target_file}, given file_path: {file_path}")

        valid_target_file= os.path.commonpath([full_path, target_file]) == full_path
        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_file):
            return f'Error: Cannot execute "{file_path}" as it is a directory'
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_file.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_file]
        
        if args is not None:
                command.extend(args)
        result = subprocess.run(
        command,                   
        cwd=full_path, 
        capture_output=True,    
        text=True,               
        timeout=30)
        
        return_string = f'Process exited with code {result.returncode}'
        if len(result.stdout) == 0 and len(result.stderr) == 0:
            return_string += ' no output produced'
        else:
            return_string += f' STDOUT:{result.stdout}. STDERR: {result.stderr}'
        return return_string

    except subprocess.SubprocessError as e:
            print(f"exception: {e}")
            return f"Error: executing Python file: {e}"
    except Exception as e:
            print(f"exception: {e}")
            return f'Error from get_files_info: "{e}"' 


