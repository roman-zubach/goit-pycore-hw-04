def get_cats_info(path):
    try:
        cats_list = []
        
        with open(path, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                
                if not line:
                    continue
                
                try:
                    parts = line.split(',')
                    
                    if len(parts) != 3:
                        raise ValueError(f"Invalid format in line: {line}")
                    
                    cat_dict = {
                        "id": parts[0],
                        "name": parts[1],
                        "age": parts[2]
                    }
                    cats_list.append(cat_dict)
                    
                except ValueError as e:
                    print(f"Warning: Could not parse line '{line}'. Error: {e}")
                    continue
        
        return cats_list
    
    except FileNotFoundError:
        print(f"Error: File '{path}' not found.")
        raise
    except Exception as e:
        print(f"Error reading file: {e}")
        raise


if __name__ == "__main__":
    try:
        cats_info = get_cats_info("cats_file.txt")
        for cat in cats_info:
            print(cat)
    except FileNotFoundError:
        print("Test file not found. Please create cats_file.txt first.")
