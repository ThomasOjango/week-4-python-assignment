def modify_content(content):
    # Example modification: convert text to uppercase
    return content.upper()

import os

def process_file():
    filename = "kenyan_data_log.txt"  # Predefined input file

    if not os.path.isfile(filename):
        print(f"❌ Error: '{filename}' not found.")
        return

    try:
        with open(filename, 'r', encoding='utf-8') as file:
            original_content = file.read()
            print("✅ File read successfully.")
    except IOError:
        print(f"❌ Error: Cannot read '{filename}'.")
        return

    modified_content = modify_content(original_content)

    new_filename = "modified_kenyan_data_log.txt"
    try:
        with open(new_filename, 'w', encoding='utf-8') as new_file:
            new_file.write(modified_content)
            print(f"🎉 Modified content written to '{new_filename}'.")
    except IOError:
        print(f"❌ Error: Could not write to '{new_filename}'.")

process_file()
