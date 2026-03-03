import sys
from pathlib import Path
from colorama import Fore, Style, init

init(autoreset=True)


def display_directory_structure(path, prefix="", is_last=True):
    try:
        path_obj = Path(path)
        
        if not path_obj.exists():
            print(f"{Fore.RED}Error: Path '{path}' does not exist.{Style.RESET_ALL}")
            return
        
        if not path_obj.is_dir():
            print(f"{Fore.RED}Error: '{path}' is not a directory.{Style.RESET_ALL}")
            return
        
        try:
            items = sorted(path_obj.iterdir(), key=lambda x: (not x.is_dir(), x.name))
        except PermissionError:
            print(f"{Fore.RED}Error: Permission denied to access '{path}'.{Style.RESET_ALL}")
            return
        
        for index, item in enumerate(items):
            is_last_item = index == len(items) - 1
            current_prefix = "└── " if is_last_item else "├── "
            next_prefix = prefix + ("    " if is_last_item else "│   ")
            
            if item.is_dir():
                print(f"{prefix}{current_prefix}{Fore.BLUE}{item.name}{Style.RESET_ALL}")
                display_directory_structure(item, next_prefix, is_last_item)
            else:
                print(f"{prefix}{current_prefix}{Fore.GREEN}{item.name}{Style.RESET_ALL}")
    
    except Exception as e:
        print(f"{Fore.RED}Error: {e}{Style.RESET_ALL}")


def main():
    if len(sys.argv) != 2:
        print(f"{Fore.YELLOW}Usage: python task_03.py <directory_path>{Style.RESET_ALL}")
        sys.exit(1)
    
    directory_path = sys.argv[1]
    print(f"{Fore.CYAN}{directory_path}{Style.RESET_ALL}")
    display_directory_structure(directory_path)


if __name__ == "__main__":
    main()
