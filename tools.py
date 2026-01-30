import os
from typing import List
from langchain_core.tools import tool

DATA_DIRECTORY = "/Users/adarshthakur/Desktop/agent/data"


@tool
def list_files() -> List[str]:
    """
    List all files in the data directory.
    Use this tool to see what files are available to read.
    """
    files: List[str] = []
    for entry in os.listdir(DATA_DIRECTORY):
        full_path = os.path.join(DATA_DIRECTORY, entry)
        if os.path.isfile(full_path):
            files.append(entry)
    return files


@tool
def read_file(file_name: str) -> str:
    """
    Read a file from the data directory and return its contents.
    
    Args:
        file_name: The name of the file to read (e.g., 'india.md')
    """
    file_path = os.path.join(DATA_DIRECTORY, file_name)
    
    if not os.path.exists(file_path):
        return f"Error: File '{file_name}' not found in the data directory."
    
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    max_chars = 4000
    if len(content) > max_chars:
        return (
            f"File is large ({len(content)} characters). "
            f"Here are the first {max_chars} characters:\n\n{content[:max_chars]}"
        )
    return content



tools = [list_files, read_file]
