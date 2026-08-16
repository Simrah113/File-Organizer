import os
import shutil

# ==========================================
# FILE ORGANIZER
# ==========================================

print("=" * 45)
print("          FILE ORGANIZER")
print("=" * 45)

# ==========================================
# 1. FOLDER SETUP
# ==========================================

folder = "downloads"

print()
print("Target Folder:", folder)

# Check if folder exists
if not os.path.exists(folder):
    print()
    print("ERROR: Folder not found.")
    print("Please check the folder name.")
    exit()

# Check if the path is actually a folder
if not os.path.isdir(folder):
    print()
    print("ERROR: The given path is not a folder.")
    exit()

print("Folder found successfully!")

# ==========================================
# 2. COUNTERS
# ==========================================

images_count = 0
documents_count = 0
videos_count = 0
audio_count = 0
others_count = 0

# ==========================================
# 3. GET FILES
# ==========================================

files = os.listdir(folder)

# Check empty folder
if len(files) == 0:
    print()
    print("Folder is empty.")
    print("Nothing to organize.")
    exit()

print()
print("Files found:", len(files))

# ==========================================
# 4. PROCESS EACH FILE
# ==========================================

for file in files:

    # Create complete file path
    file_path = os.path.join(folder, file)

    # Process only files
    if os.path.isfile(file_path):

        print()
        print("-" * 45)
        print("Processing:", file)

        # ==================================
        # 5. GET EXTENSION
        # ==================================

        name, extension = os.path.splitext(file)

        extension = extension.lower()

        print("Extension:", extension)

        # ==================================
        # 6. DECIDE CATEGORY
        # ==================================

        if extension in [".jpg", ".jpeg", ".png"]:
            category = "Images"

        elif extension in [".pdf", ".txt", ".docx"]:
            category = "Documents"

        elif extension in [".mp4", ".mkv"]:
            category = "Videos"

        elif extension in [".mp3", ".wav"]:
            category = "Audio"

        else:
            category = "Others"

        print("Category:", category)

        # ==================================
        # 7. CREATE CATEGORY FOLDER
        # ==================================

        category_folder = os.path.join(
            folder,
            category
        )

        os.makedirs(
            category_folder,
            exist_ok=True
        )

        # ==================================
        # 8. CREATE SOURCE PATH
        # ==================================

        source = os.path.join(
            folder,
            file
        )

        # ==================================
        # 9. CREATE DESTINATION PATH
        # ==================================

        destination = os.path.join(
            category_folder,
            file
        )

        # ==================================
        # 10. DUPLICATE CHECK
        # ==================================

        if os.path.exists(destination):

            print("WARNING: File already exists.")
            print("Skipped:", file)

        else:

            # ==================================
            # 11. MOVE FILE
            # ==================================

            try:

                shutil.move(
                    source,
                    destination
                )

                print("SUCCESS: File moved.")

                # Increase count only after successful move
                if category == "Images":
                    images_count += 1

                elif category == "Documents":
                    documents_count += 1

                elif category == "Videos":
                    videos_count += 1

                elif category == "Audio":
                    audio_count += 1

                else:
                    others_count += 1

            except Exception as error:

                print("ERROR: File could not be moved.")
                print("Reason:", error)

# ==========================================
# 12. FINAL SUMMARY
# ==========================================

print()
print()
print("=" * 45)
print("       ORGANIZATION COMPLETE")
print("=" * 45)

print()
print("Images    :", images_count)
print("Documents :", documents_count)
print("Videos    :", videos_count)
print("Audio     :", audio_count)
print("Others    :", others_count)

print()
print("=" * 45)
print("       FILE ORGANIZER FINISHED")
print("=" * 45)