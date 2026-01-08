# PST to EML Converter

This is a simple Python script to convert emails from a PST file into individual EML files, preserving the folder structure.

---

## Requirements

* Python 3.8+
* Debian-based system (Kali, Parrot, Ubuntu)

### System packages

```bash
sudo apt install libpff-dev python3-pypff -y
```

### Python packages

No pip packages are required; `pypff` is installed via apt.

---

## Setup

1. Clone the repository:

```bash
git clone https://github.com/5urg3on/pst2eml.git
```

2. Navigate into the project directory:

```bash
cd pst2eml
```

3. Place your PST file in this folder, e.g., `oracoutlook.pst`.

---

## Usage

Run the script with your PST file as argument:

```bash
python3 pst2eml.py <your-pst-file.pst>
```

Example:

```bash
python3 pst2eml.py oracoutlook.pst
```

* ![Convert Succesful](pst2eml.png)

* Output emails will be in the `eml_output` folder.
* Folder structure from the PST is preserved, e.g.:

```
eml_output/
└─ Top of Outlook Data File/
   ├─ Inbox/
   ├─ Sent Items/
   ├─ Archive/
   ├─ Calendar/
```

---

## Optional: Zip for Import

To import emails into an email service like Zoho:

```bash
# Navigate to the eml_output folder
cd eml_output

# Zip the entire Top of Outlook Data File folder
zip -r eml_output.zip "Top of Outlook Data File"
```

* The resulting `eml_output.zip` preserves the folder structure and can be uploaded to your email service.
* You can check inside `Top of Outlook Data File` to verify emails before zipping.

---

## Notes

* Emails without headers or body are safely skipped.
* HTML and plain text bodies are handled.
* Corrupt or missing messages will not crash the script.

---

## License

This project is free to use and modify.

---
