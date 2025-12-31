import os
import shutil

TARGET_DIR = "c:\File-Automation" 

def organize_files(directory):
    """
    Organizes files in a given directory into subfolders based on file extension.
    """
    print(f"Starting organization in: {directory}")

    # Iterate over all files and folders in the target directory
    for filename in os.listdir(directory):
        
        if os.path.isdir(os.path.join(directory, filename)) or filename == os.path.basename(__file__):
            continue

        # Get the full path of the file
        file_path = os.path.join(directory, filename)

        # Get the file extension (e.g., '.pdf', '.txt')
        # os.path.splitext returns a tuple: (root, ext)
        _, file_extension = os.path.splitext(filename)
        
        # Remove the dot and convert to uppercase for the folder name (e.g., 'PDF')
        if not file_extension: # Skip files with no extension
            continue
        
        # Create a descriptive folder name (e.g., 'PDF_FILES')
        folder_name = f"{file_extension[1:].upper()}_FILES"
        destination_folder = os.path.join(directory, folder_name)

        # 4. Create the destination folder if it doesn't exist
        if not os.path.exists(destination_folder):
            os.makedirs(destination_folder)
            print(f"Created folder: {folder_name}")

        # 5. Move the file
        try:
            shutil.move(file_path, os.path.join(destination_folder, filename))
            print(f"Moved: {filename} -> {folder_name}")
        except Exception as e:
            print(f"Error moving {filename}: {e}")

    print("File organization complete!")

# Run the function
organize_files(TARGET_DIR)