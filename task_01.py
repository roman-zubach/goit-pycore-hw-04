def total_salary(path):
    try:
        total = 0
        count = 0
        
        with open(path, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                
                if not line:
                    continue
                
                try:
                    parts = line.split(',')
                    
                    if len(parts) != 2:
                        raise ValueError(f"Invalid format in line: {line}")
                    
                    salary = int(parts[1])
                    total += salary
                    count += 1
                    
                except ValueError as e:
                    print(f"Warning: Could not parse line '{line}'. Error: {e}")
                    continue
        
        if count == 0:
            print("Warning: No valid salary records found in the file.")
            return (0, 0)
        
        average = total // count
        
        return (total, average)
    
    except FileNotFoundError:
        print(f"Error: File '{path}' not found.")
        raise
    except Exception as e:
        print(f"Error reading file: {e}")
        raise


if __name__ == "__main__":
    try:
        total, average = total_salary("salary_file.txt")
        print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")
    except FileNotFoundError:
        print("Test file not found. Please create salary_file.txt first.")
