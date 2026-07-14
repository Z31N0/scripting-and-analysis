#!/usr/bin/env python3
import os
import sys
import time
import threading
from getpass import getpass
import hashlib
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.backends import default_backend
import base64
import mimetypes


class Spinner:
    """Simple terminal spinner animation to indicate processing activity."""

    def __enter__(self):
        self.running = True
        self.spinner_thread = threading.Thread(target=self._spin)
        self.spinner_thread.start()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.running = False
        self.spinner_thread.join()
        sys.stdout.write('\r')
        sys.stdout.flush()

    def _spin(self):
        """Internal method for spinning animation."""
        chars = '|/-\\'
        i = 0
        while self.running:
            sys.stdout.write(f'\r{chars[i]} Working...')
            sys.stdout.flush()
            i = (i + 1) % len(chars)
            time.sleep(0.1)


class StegoCryptCLI:
    """Main CLI app class for file encryption and basic steganography."""

    def __init__(self):
        self.clear_screen()
        self.show_banner()

    def clear_screen(self):
        """Clear the terminal screen based on OS."""
        os.system('cls' if os.name == 'nt' else 'clear')

    def show_banner(self):
        """Display an ASCII art banner and app description."""
        BANNER = r"""
                 ________  ___  ___  ________  ___        ________  
                |\   ____\|\  \|\  \|\  ___  \|\  \      |\_____  \ 
                \ \  \___|\ \  \\\  \ \____   \ \  \      \|___/  /|
                 \ \_____  \ \   __  \|____|\  \ \  \         /  / /
                  \|____|\  \ \  \ \  \  __\_\  \ \  \____   /  / / 
                    ____\_\  \ \__\ \__\|\_______\ \_______\/__/ /  
                   |\_________\|__|\|__|\|_______|\|_______||__|/   
                   \|_________|"""
        HEADER = """
                ****************************************************************
                * Secure File Encryption and Image Steganography               *
                * Made by Zeiniddin@Howest                                     *
                ****************************************************************
                """
        print(BANNER)
        print(HEADER)

    def print_main_menu(self):
        """Display the options available in the main menu."""
        print("1. Encrypt File")
        print("2. Decrypt File")
        print("3. Hide File in Image")
        print("4. Extract File from Image")
        print("0. Exit")

    def get_file_path(self, prompt, check_exists=True, extensions=None):
        """
        Ask user for a file path and validate it.

        Args:
            prompt (str): Prompt message to show.
            check_exists (bool): Whether the file must exist.
            extensions (list[str]): Optional allowed extensions.

        Returns:
            str or None: Validated file path or None if invalid after retries.
        """
        retries = 3
        for attempt in range(retries):
            path = input(prompt).strip()

            if check_exists and not os.path.exists(path):
                print(f"File not found! Attempts remaining: {retries - attempt - 1}")
                continue

            if extensions:
                ext = os.path.splitext(path)[1].lower()
                if ext not in extensions:
                    print(f"Error: Only {', '.join(extensions)} files supported!")
                    continue

            return path

        print("Maximum attempts reached. Returning to menu...")
        return None

    def generate_key(self, password, salt=None):
        """
        Generate a secure AES key from the user's password using PBKDF2-HMAC-SHA256.

        Args:
            password (str): User password.
            salt (bytes): Optional 16-byte salt (random if not provided).

        Returns:
            tuple: (base64-encoded key, used salt)
        """
        if salt is None:
            salt = os.urandom(16)
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=100000,
            backend=default_backend()
        )
        key = base64.urlsafe_b64encode(kdf.derive(password.encode()))
        return key, salt

    def encrypt_file(self, input_path, output_path, password):
        """
        Encrypt the input file and write it to the output file.

        The output contains the salt prepended to the encrypted content.
        """
        key, salt = self.generate_key(password)
        cipher = Fernet(key)

        with open(input_path, 'rb') as f:
            data = f.read()

        encrypted = cipher.encrypt(data)

        with open(output_path, 'wb') as f:
            f.write(salt + encrypted)

    def decrypt_file(self, input_path, output_path, password):
        """
        Decrypt the encrypted input file using password and save to output path.
        Raises ValueError if password is incorrect or file is corrupt.
        """
        with open(input_path, 'rb') as f:
            salt = f.read(16)
            encrypted = f.read()

        key, _ = self.generate_key(password, salt)
        cipher = Fernet(key)

        try:
            decrypted = cipher.decrypt(encrypted)
        except:
            raise ValueError("Incorrect password or corrupted file")

        with open(output_path, 'wb') as f:
            f.write(decrypted)

    def hide_file_in_image(self, image_path, file_path, output_path, password):
        """
        Encrypt a file, then hide it inside an image using a simple marker method.
        Note: This is not true steganography (e.g. LSB); just basic binary appending.
        """
        temp_encrypted = "temp_encrypted.bin"
        self.encrypt_file(file_path, temp_encrypted, password)

        with open(image_path, 'rb') as img_f:
            img_data = img_f.read()

        with open(temp_encrypted, 'rb') as file_f:
            file_data = file_f.read()

        combined = img_data + b'STEGO_MARKER' + file_data

        with open(output_path, 'wb') as out_f:
            out_f.write(combined)

        os.remove(temp_encrypted)

    def extract_file_from_image(self, image_path, output_path, password):
        """
        Extract an encrypted file from a marked image and decrypt it.
        Expects a b'STEGO_MARKER' delimiter.
        """
        with open(image_path, 'rb') as f:
            data = f.read()

        marker = b'STEGO_MARKER'
        if marker not in data:
            raise ValueError("No hidden file found in image")

        file_data = data.split(marker)[1]

        temp_encrypted = "temp_extracted.bin"
        with open(temp_encrypted, 'wb') as f:
            f.write(file_data)

        self.decrypt_file(temp_encrypted, output_path, password)
        os.remove(temp_encrypted)

    def get_password(self, prompt, confirm=False):
        """
        Ask user to enter a password securely with optional confirmation.

        Ensures minimum 8 characters and matching confirmation if enabled.
        """
        while True:
            password = getpass(prompt).strip()
            if not password:
                print("Password cannot be empty!")
                continue

            if len(password) < 8:
                print("Password must be at least 8 characters!")
                continue

            if confirm:
                confirm_pw = getpass("Confirm password: ").strip()
                if password != confirm_pw:
                    print("Passwords don't match!")
                    continue

            return password

    def encrypt_flow(self):
        """Interactive flow for encrypting a file from the CLI."""
        self.clear_screen()
        print("=== ENCRYPT FILE ===")

        try:
            input_path = self.get_file_path("\nFile to encrypt: ")
            if not input_path:
                return

            default_output = f"{input_path}.enc"
            output_path = input(f"\nOutput file [default: {default_output}]: ").strip() or default_output

            password = self.get_password("\nEncryption password: ", confirm=True)

            print("\nEncrypting...")
            with Spinner():
                self.encrypt_file(input_path, output_path, password)

            print(f"\nSuccess! File encrypted and saved to {output_path}")
            self.show_file_info(output_path)

        except Exception as e:
            print(f"\nError: {str(e)}")

    def decrypt_flow(self):
        """Interactive flow for decrypting an encrypted file."""
        self.clear_screen()
        print("=== DECRYPT FILE ===")

        try:
            input_path = self.get_file_path("\nFile to decrypt: ")
            if not input_path:
                return

            default_output = input_path.replace('.enc', '') if input_path.endswith('.enc') else f"{input_path}.dec"
            output_path = input(f"\nOutput file [default: {default_output}]: ").strip() or default_output

            password = self.get_password("\nDecryption password: ")

            print("\nDecrypting...")
            with Spinner():
                self.decrypt_file(input_path, output_path, password)

            print(f"\nSuccess! File decrypted and saved to {output_path}")
            self.show_file_info(output_path)

            # Try to determine original file type using mimetypes
            mime = mimetypes.guess_type(output_path)[0]
            if mime:
                print(f"\nDetected file type: {mime}")
                if input("Rename with proper extension? [Y/n]: ").lower() != 'n':
                    ext = mimetypes.guess_extension(mime)
                    if ext:
                        new_path = f"{os.path.splitext(output_path)[0]}{ext}"
                        os.rename(output_path, new_path)
                        print(f"Renamed to {new_path}")

        except Exception as e:
            print(f"\nError: {str(e)}")

    def hide_flow(self):
        """Interactive flow for hiding an encrypted file inside an image."""
        self.clear_screen()
        print("=== HIDE FILE IN IMAGE ===")

        try:
            image_path = self.get_file_path("\nCover image path: ", extensions=['.png', '.jpg', '.bmp'])
            if not image_path:
                return

            file_path = self.get_file_path("\nFile to hide: ")
            if not file_path:
                return

            default_output = f"secret_{os.path.basename(image_path)}"
            output_path = input(f"\nOutput image [default: {default_output}]: ").strip() or default_output

            password = self.get_password("\nEncryption password: ", confirm=True)

            print("\nProcessing...")
            with Spinner():
                self.hide_file_in_image(image_path, file_path, output_path, password)

            print(f"\nSuccess! File hidden in {output_path}")
            self.show_file_info(output_path)

        except Exception as e:
            print(f"\nError: {str(e)}")

    def extract_flow(self):
        """Interactive flow for extracting a hidden file from an image."""
        self.clear_screen()
        print("=== EXTRACT FILE FROM IMAGE ===")

        try:
            image_path = self.get_file_path("\nImage with hidden file: ", extensions=['.png', '.jpg', '.bmp'])
            if not image_path:
                return

            default_output = "extracted_secret.bin"
            output_path = input(f"\nOutput file [default: {default_output}]: ").strip() or default_output

            password = self.get_password("\nDecryption password: ")

            print("\nExtracting...")
            with Spinner():
                self.extract_file_from_image(image_path, output_path, password)

            print(f"\nSuccess! File extracted to {output_path}")
            self.show_file_info(output_path)

            # Offer to rename with appropriate extension
            mime = mimetypes.guess_type(output_path)[0]
            if mime:
                print(f"\nDetected file type: {mime}")
                if input("Rename with proper extension? [Y/n]: ").lower() != 'n':
                    ext = mimetypes.guess_extension(mime)
                    if ext:
                        new_path = f"{os.path.splitext(output_path)[0]}{ext}"
                        os.rename(output_path, new_path)
                        print(f"Renamed to {new_path}")

        except Exception as e:
            print(f"\nError: {str(e)}")

    def show_file_info(self, path):
        """Display size and MD5 hash for a file."""
        if os.path.exists(path):
            size = os.path.getsize(path) / 1024  # in KB
            print(f"\nFile Info: {path}")
            print(f"Size: {size:.2f} KB")
            print(f"MD5: {self.get_file_hash(path)}")

    def get_file_hash(self, path):
        """Calculate the MD5 hash of a file for verification."""
        hash_md5 = hashlib.md5()
        with open(path, "rb") as f:
            for chunk in iter(lambda: f.read(4096), b""):
                hash_md5.update(chunk)
        return hash_md5.hexdigest()

    def run(self):
        """Main loop for CLI interaction."""
        while True:
            self.print_main_menu()
            choice = input("\nYour choice (0-4): ").strip()
            match choice:
                case '1':
                    self.encrypt_flow()
                case '2':
                    self.decrypt_flow()
                case '3':
                    self.hide_flow()
                case '4':
                    self.extract_flow()
                case '0':
                    print("\nGoodbye!")
                    time.sleep(1)
                    break
                case _:
                    print("Invalid choice!")

            input("\nPress Enter to continue...")
            self.clear_screen()
            self.show_banner()

def main():
    cli = StegoCryptCLI()
    cli.run()

if __name__ == "__main__":
    main()

