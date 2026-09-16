def read_log_file(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return file.readlines()

    except FileNotFoundError:
        raise FileNotFoundError(f"Log file not found: {file_path}")