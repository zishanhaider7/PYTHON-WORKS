

| Method                  | What it Does                            |
| ----------------------- | --------------------------------------- |
| `os.getcwd()`           | Gets the current working directory path |
| `os.chdir(path)`        | Changes the current directory           |
| `os.listdir(path)`      | Returns all files and folders as a list |
| `os.mkdir(path)`        | Creates a single directory              |
| `os.makedirs(path)`     | Creates multiple nested directories     |
| `os.rmdir(path)`        | Removes an empty directory              |
| `os.removedirs(path)`   | Removes nested empty directories        |
| `os.remove(path)`       | Deletes a file                          |
| `os.unlink(path)`       | Deletes a file (same as remove)         |
| `os.rename(src, dst)`   | Renames a file or directory             |
| `os.replace(src, dst)`  | Replaces destination with source        |
| `os.scandir(path)`      | Scans a directory efficiently           |
| `os.walk(path)`         | Traverses all folders and subfolders    |
| `os.system(cmd)`        | Executes a system command               |
| `os.cpu_count()`        | Returns the number of CPU cores         |
| `os.getlogin()`         | Returns the current username            |
| `os.getpid()`           | Returns current process ID              |
| `os.getppid()`          | Returns parent process ID               |
| `os.kill(pid, sig)`     | Terminates a process                    |
| `os.getenv(var)`        | Gets an environment variable            |
| `os.putenv(var, value)` | Sets an environment variable            |
| `os.unsetenv(var)`      | Removes an environment variable         |
| `os.environ`            | Dictionary of all environment variables |


import os  

# if(not os.path.exists("Og_code") ):
#     os.mkdir("Og_code")   # os.mkdir is used to make directory


# for i in range(1,101):
#     os.mkdir(f"Og_code/Day {i}")


for i in range(1,101):
    os.rename(f"Godlike/Tutorial{i}",f"Godlike/Tutorial {i}")


# os.rename("Og_code","Godlike")


# folders = os.listdir("Godlike")

# for folder in folders:
#     print(folder)


