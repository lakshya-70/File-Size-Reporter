#67th github project --> File Size Reporter 
print('----------File Size Reporter ----------')
import os


def format_size(size_in_bytes):
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if size_in_bytes < 1024.0:
            return f"{size_in_bytes:.2f} {unit}"
        size_in_bytes /= 1024.0


def get_file_sizes(folder):
    files = []
    for item in os.listdir(folder):
        path = os.path.join(folder, item)
        if os.path.isfile(path):
            size = os.path.getsize(path)
            files.append((size, item))
    return files


def main():
    print("FILE SIZE REPORTER")
    
    folder = input("Folder path (or press Enter for current folder): ").strip()
    if not folder:
        folder = "."
        
    if not os.path.isdir(folder):
        print("Error: That folder does not exist.")
        return

    try:
        files = get_file_sizes(folder)
    except PermissionError:
        print("Error: You don't have permission to read this folder.")
        return

    if not files:
        print("No files found in this folder.")
        return

    files.sort(reverse=True)
    
    total_size = sum(size for size, name in files)

    print(f"\n{'Size':>10} | File Name")
    print("-" * 40)
    
    for size, name in files:
        print(f"{format_size(size):>10} | {name}")

    print("-" * 40)
    print(f"Total folder size: {format_size(total_size)}")


main()