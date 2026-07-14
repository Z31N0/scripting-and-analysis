import os
import sys
import tempfile
import unittest
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
from stego_crypt import StegoCryptCLI

def test_encrypt_and_decrypt_file():
    cli = StegoCryptCLI()

    # Create a temp file to encrypt
    with tempfile.NamedTemporaryFile(delete=False) as temp_in:
        temp_in.write(b"Secret Message")
        temp_input_path = temp_in.name

    password = "strongpassword"
    temp_enc_path = temp_input_path + ".enc"
    temp_out_path = temp_input_path + ".out"

    # Encrypt the file
    cli.encrypt_file(temp_input_path, temp_enc_path, password)
    assert os.path.exists(temp_enc_path)

    # Decrypt the file
    cli.decrypt_file(temp_enc_path, temp_out_path, password)
    assert os.path.exists(temp_out_path)

    with open(temp_out_path, "rb") as f:
        assert f.read() == b"Secret Message"

    # Cleanup
    os.remove(temp_input_path)
    os.remove(temp_enc_path)
    os.remove(temp_out_path)

def test_hide_and_extract_file_in_image():
    cli = StegoCryptCLI()

    # Use a small valid image file
    sample_image = "test_cover.jpg"
    with open(sample_image, "wb") as img:
        img.write(os.urandom(1024))  # Just a fake image file for testing

    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(b"My Hidden Data")
        hidden_path = temp_file.name

    stego_output = "stego_image.jpg"
    extracted_output = "extracted_data.bin"
    password = "testpass123"

    cli.hide_file_in_image(sample_image, hidden_path, stego_output, password)
    assert os.path.exists(stego_output)

    cli.extract_file_from_image(stego_output, extracted_output, password)
    with open(extracted_output, "rb") as f:
        assert f.read() == b"My Hidden Data"

    # Cleanup
    os.remove(sample_image)
    os.remove(hidden_path)
    os.remove(stego_output)
    os.remove(extracted_output)
