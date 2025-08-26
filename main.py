from dataclasses import dataclass #creating classes for data storage
from datetime import datetime #to allow data and time working
from typing import List #turns variable to list
import os.path #provides utilities for working with file paths

@dataclass #tells python to add constructors
class CodeFile:
    file_path: str #stores the location of the file
    content: str #holds the actual code 
    language: str #tells what the programming language te string is using
    last_update: datetime #records file manipulation time


@dataclass
class GitCommit:
    hash: str #is a unique string that identifies the commit
    message: str #is a short description of what the commit does.
    author: str #is the name of the person who made the commit
    date: datetime #is when the commit was made.

@dataclass
class FileChange: 
    file_path: str # is the location of the file that was changed.
    commit_hash: str #links this change to a specific commit.
    diff_content: str #is a string that shows what was changed in the file (for example, lines that were added or removed).




name = input("Enter your name? ")
set_file = CodeFile(
    file_path = "src/setup.py",
    content = f"print(f'Hello {name}, my name is code assistant')",
    language = 'python',
    last_update = datetime.now()

)
print(set_file)
    
commit = GitCommit(
        hash = "A1B2c3d4",
        message = "Inital commit",
        author = "Oluwatomi Adenekan",
        date = datetime.now()
    )
    
print(commit)
    

change =  FileChange(
        file_path = "src/setup.py",
        commit_hash = "A1B2c3d4",
        diff_content = "+ print('Hell, World!')"
    
    )

print(change)
    