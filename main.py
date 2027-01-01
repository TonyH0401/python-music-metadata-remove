import os
import sys
import shutil
from dotenv import load_dotenv
from pathlib import Path
from mutagen import id3, apev2

load_dotenv()

# Constant:
if getattr(sys, 'frozen', False):
    BASE_PATH = os.path.dirname(sys.executable)  # Packaged as .exe
else:
    BASE_PATH = os.path.dirname(os.path.abspath(__file__))  # Running as .py
SRC_DIR = "raw_music_src"
DEST_DIR = "convert_music_dest"


def src_and_dest_dir_prep(src_dir_exist, dest_dir_exist):
    result = None

    if src_dir_exist == False and dest_dir_exist == False:
        input_str = "Preperation: Both directories don't exist, do you want to create the both? [y/n]:"
        no_str = "Preperation: Not creating both directories! Closing program..."
        yes_str = "Perperation: Creating both directories!"

        result = prep_terminal(input_str, yes_str, no_str)

        if result == True:
            try:
                os.makedirs(SRC_DIR)
                os.makedirs(DEST_DIR)
                print("Preperation: Both the src/ and dest/ directories created!")
            except FileExistsError:
                print("Folders already exists")
    else:
        if src_dir_exist == False:
            input_str = "Preperation: The src/ directory is missing, do you want to create the src/ directory? [y/n]:"
            no_str = "Preperation: Not creating the src/ directory! Closing program..."
            yes_str = "Preperation: Creating the src/ directory!"

            result = prep_terminal(input_str, yes_str, no_str)

            if result == True:
                try:
                    os.makedirs(SRC_DIR)
                    print("Preperation: The src/ directory created!")
                except FileExistsError:
                    print("Folder already exists")
        elif dest_dir_exist == False:
            input_str = "Preperation: The dest/ directory is missing, do you want to create the dest/ directory? [y/n]:"
            no_str = "Preperation: Not creating the dest/ directory! Closing program..."
            yes_str = "Preperation: Creating the dest/ directory!"

            result = prep_terminal(input_str, yes_str, no_str)

            if result == True:
                try:
                    os.makedirs(DEST_DIR)
                    print("Preperation: The dest/ directory created!")
                except FileExistsError:
                    print("Folder already exists")

    return result


def prep_terminal(input_str="", yes_str="", no_str=""):
    result = False

    while True:
        try:
            answer = input(f"{input_str} ").strip().lower()
            if not answer:
                continue
            elif answer == "n":
                print(f"{no_str}")
                break
            elif answer == "y":
                print(f"{yes_str}")
                result = True
                break
            else:
                print(f"Unknown command: {answer}")
        except KeyboardInterrupt:
            print("\nExiting program...")
            break

    return result


def main():
    result = False
    print("Welcome! Type 'help' for commands, 'exit' to quit, 'convert' to remove metadata")

    while True:
        try:
            # Terminal
            command = input(">>> ").strip().lower()
            if not command:
                continue
            elif command == "exit":
                print("Exiting program...")
                result = False
                break
            elif command == "help":
                print(
                    "Commands: Type 'help' for commands, 'exit' to quit, 'convert' to remove metadata")
            elif command == "convert":
                print("Executing Conversion...")
                result = True
                break
            else:
                print(f"Unknown command: {command}")
        except KeyboardInterrupt:
            print("\nExiting program...")
            result = False
            break

    return result


def has_non_mp3_files(src_dir):
    src = Path(src_dir)
    non_mp3 = []

    for f in src.iterdir():
        if f.is_file() and f.suffix.lower() != ".mp3":
            non_mp3.append(f)
    if non_mp3:
        return True
    return False


def mp3_medata_remove(src_dir, dest_dir):
    for mp3_file in Path(src_dir).iterdir():
        ok = True

        # Delete ID3 metadata
        try:
            id3.ID3(mp3_file).delete()
        except id3.ID3NoHeaderError:
            pass  # If no ID3 exist, pass
        except Exception as e:
            print(f"Exception: ID3 delete failed for {mp3_file.name}: {e}")
            ok = False

        # Delete APEv2 metadate
        try:
            apev2.delete(mp3_file)
        except apev2.APENoHeaderError:
            pass  # If no APEv2 exist, pass
        except Exception as e:
            print(f"Exception: APEv2 delete failed for {mp3_file.name}: {e}")
            ok = False

        # If the file has ID3 or APEv2 exceptions, skip
        if not ok:
            continue

        # New mp3 name after metadata remove
        mp3_new_name = f"cleaned_{mp3_file.name}"
        # Define target path/destination to move cleaned mp3 file
        target = Path(dest_dir) / mp3_new_name

        try:
            shutil.move(str(mp3_file), str(target))
            print(f"Moved: {mp3_file.name}")
        except FileNotFoundError:
            print(f"Exception: Source vanished: {mp3_file.name}")
        except PermissionError:
            print(
                f"Exception: File locked (close it in other apps): {mp3_file.name}")
        except OSError as e:
            print(f"Exception: Move failed for {mp3_file.name}: {e}")


def mp3_file_counter(dir):
    counter = 0
    src = Path(dir)

    for f in src.iterdir():
        if f.is_file() and f.suffix.lower() == ".mp3":
            counter += 1
    return counter


def exit_program(str):
    if str:
        print(f"{str}")
    input("Press any key to exit...")
    sys.exit()


if __name__ == "__main__":
    src_dir = os.path.join(BASE_PATH, SRC_DIR)
    dest_dir = os.path.join(BASE_PATH, DEST_DIR)
    src_dir_exist = os.path.isdir(src_dir)
    dest_dir_exist = os.path.isdir(dest_dir)

    # Check if src_dir and dest_dir exist
    if src_dir_exist == True and dest_dir_exist == True:
        print("Validation: Both directories (src/ and dest/) exist!")
        # Check if src_dir is empty
        if not any(Path(src_dir).iterdir()):
            exit_program(
                "Validation: The src/ directory is empty, please populate them with .mp3 files and restart!")
        # Check if src_dir has non-mp3 files
        if has_non_mp3_files(src_dir) == True:
            exit_program(
                "Validation: The src/ directory has non-mp3 files, please remove them and restart!")
    else:
        # Create src_dir/ and dest_dir/ if not exist
        src_and_dest_dir_prep_result = src_and_dest_dir_prep(
            src_dir_exist, dest_dir_exist)
        if src_and_dest_dir_prep_result == True:
            exit_program(
                "Preperation: Completed, please populate with .mp3 files and restart to convert!")
        else:
            exit_program("Preperation: Cancelled!")

    # Count mp3 files before processing, this is after all the validations
    pre_process_mp3_counter = mp3_file_counter(src_dir)

    # Running main() program
    main_result = main()
    if main_result == False:
        exit_program("")
    mp3_medata_remove(src_dir, dest_dir)

    # Count mp3 files after processing
    post_process_mp3_counter = mp3_file_counter(dest_dir)
    print(
        f"Total moved: There were {pre_process_mp3_counter}, and moved {post_process_mp3_counter}!")
    exit_program("")
