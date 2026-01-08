import os
import sys
import pypff

# Banner / copyright info
print("""
===============================
     PST2EML Converter
     by Sylvester Baruch
     https://www.linkedin.com/in/sylvesterbaruch
===============================
""")


if len(sys.argv) < 2:
    print("Usage: python3 pst2eml.py <pst_file>")
    sys.exit(1)

PST_FILE = sys.argv[1]
OUTPUT_DIR = "eml_output"

def clean_name(name):
    if not name:
        return "no_subject"
    return "".join(c for c in name if c.isalnum() or c in (" ", "_")).strip()

def write_body(f, message):
    try:
        if message.plain_text_body:
            body = message.plain_text_body
            if isinstance(body, bytes):
                f.write(body)
            else:
                f.write(body.encode("utf-8", errors="ignore"))
            return
    except Exception:
        pass

    try:
        body = message.html_body
        if body:
            if isinstance(body, bytes):
                f.write(body)
            else:
                f.write(body.encode("utf-8", errors="ignore"))
    except Exception:
        pass

def write_headers(f, message):
    try:
        headers = message.transport_headers
        if headers:
            if isinstance(headers, bytes):
                f.write(headers)
            else:
                f.write(headers.encode("utf-8", errors="ignore"))
            f.write(b"\n\n")
    except Exception:
        pass

def save_messages(folder, base_path):
    os.makedirs(base_path, exist_ok=True)

    for i in range(folder.number_of_sub_messages):
        try:
            message = folder.get_sub_message(i)
        except Exception:
            continue

        subject = clean_name(message.subject)
        eml_path = os.path.join(base_path, f"{i}_{subject}.eml")

        with open(eml_path, "wb") as f:
            write_headers(f, message)
            write_body(f, message)

    for j in range(folder.number_of_sub_folders):
        try:
            sub = folder.get_sub_folder(j)
            folder_name = clean_name(sub.name)
            save_messages(sub, os.path.join(base_path, folder_name))
        except Exception:
            continue

def main():
    pst = pypff.file()
    pst.open(PST_FILE)

    root = pst.get_root_folder()
    save_messages(root, OUTPUT_DIR)

    pst.close()
    print("PST to EML conversion completed")

if __name__ == "__main__":
    main()
