#!/usr/bin/env python3
import paramiko
import getpass
import logging
import os
from pathlib import Path
from typing import Optional


class SFTPManager:
    """Secure file transfer with multiple auth methods including OpenSSH key support"""

    def __init__(self, host: str, port: int = 22):
        self.host = host
        self.port = port
        self.ssh = paramiko.SSHClient()
        self.ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        self.logger = logging.getLogger("SFTPManager")

    def _validate_key(self, key_path: str, passphrase: Optional[str] = None) -> Optional[paramiko.PKey]:
        """Validate and load SSH key, supporting both PEM and OpenSSH formats"""
        key_path = os.path.expanduser(key_path)  # Handle ~ expansion

        if not os.path.exists(key_path):
            self.logger.error(f"Key file not found: {key_path}")
            return None

        try:
            # First try standard RSA/DSA/ECDSA keys
            for key_class in [paramiko.RSAKey, paramiko.ECDSAKey, paramiko.DSSKey]:
                try:
                    return key_class.from_private_key_file(key_path, password=passphrase)
                except paramiko.ssh_exception.SSHException:
                    continue

            # Try OpenSSH format if available (Paramiko 2.9+)
            if hasattr(paramiko, 'Ed25519Key'):
                try:
                    return paramiko.Ed25519Key.from_private_key_file(key_path, password=passphrase)
                except:
                    pass

            # Final fallback for newer OpenSSH format
            with open(key_path) as f:
                key_data = f.read()
                if "OPENSSH PRIVATE KEY" in key_data:
                    self.logger.warning("OpenSSH format key detected - consider converting to PEM format")
                    # Try with OpenSSH key parser if available
                    if hasattr(paramiko, 'OpenSSHKey'):
                        try:
                            return paramiko.OpenSSHKey.from_private_key(key_data, password=passphrase)
                        except:
                            pass
                    raise paramiko.ssh_exception.SSHException(
                        "OpenSSH format key requires Paramiko 2.9+ or conversion to PEM")

            raise paramiko.ssh_exception.SSHException("Unsupported key format")
        except Exception as e:
            self.logger.error(f"Key validation failed: {e}")
            return None

    def connect(self, username: str, **auth_kwargs) -> bool:
        """Establish connection with flexible auth"""
        try:
            if all(k in auth_kwargs for k in ['password', 'key_path']):
                # MFA Connection
                key = self._validate_key(auth_kwargs['key_path'], auth_kwargs.get('key_passphrase'))
                if not key:
                    return False
                self.ssh.connect(self.host, self.port, username,
                                 auth_kwargs['password'], pkey=key)
            elif 'key_path' in auth_kwargs:
                # Key-based Auth
                key = self._validate_key(auth_kwargs['key_path'], auth_kwargs.get('key_passphrase'))
                if not key:
                    return False
                self.ssh.connect(self.host, self.port, username, pkey=key)
            else:
                # Password Auth
                self.ssh.connect(self.host, self.port, username, auth_kwargs['password'])
            self.logger.info("Authentication successful")
            return True
        except Exception as e:
            self.logger.error(f"Connection failed: {e}")
            return False

    def transfer_file(self, local_path: str, remote_path: str) -> bool:
        """Secure file transfer with improved error handling"""
        if not os.path.exists(local_path):
            self.logger.error(f"Local file not found: {local_path}")
            return False

        try:
            with self.ssh.open_sftp() as sftp:
                # Check remote directory exists
                remote_dir = os.path.dirname(remote_path)
                if remote_dir:  # Not root directory
                    try:
                        sftp.stat(remote_dir)
                    except IOError:
                        self.logger.error(f"Remote directory doesn't exist: {remote_dir}")
                        return False

                # Check write permissions
                try:
                    test_file = remote_path + '.test'
                    sftp.put(local_path, test_file)
                    sftp.remove(test_file)
                except IOError as e:
                    self.logger.error(f"Write permission denied: {e}")
                    return False

                # Actual transfer
                sftp.put(local_path, remote_path)
                self.logger.info(f"Successfully transferred {local_path} to {remote_path}")
                return True
        except Exception as e:
            self.logger.error(f"Transfer failed: {str(e)}")
            return False

    def close(self):
        """Clean up connection"""
        if self.ssh.get_transport() and self.ssh.get_transport().is_active():
            self.ssh.close()
            self.logger.info("Connection closed")


def main():
    logging.basicConfig(level=logging.INFO)

    print("=== Secure File Transfer Tool ===")
    host = input("Remote host: ").strip()
    port = int(input("SSH port (22): ") or 22)
    username = input("Username: ").strip()

    print("\nAuthentication Methods:")
    print("1. Password")
    print("2. SSH Key")
    print("3. Multi-Factor (Password + Key)")
    choice = input("Select method (1-3): ").strip()

    auth = {}
    if choice in ["1", "3"]:
        auth['password'] = getpass.getpass("Password: ")
    if choice in ["2", "3"]:
        auth['key_path'] = input("Private key path [~/.ssh/id_rsa]: ").strip() or "~/.ssh/id_rsa"
        if input("Key has passphrase? (y/n): ").lower() == 'y':
            auth['key_passphrase'] = getpass.getpass("Key passphrase: ")

    local_file = input("\nLocal file path: ").strip()
    remote_path = input("Remote destination path: ").strip()

    manager = SFTPManager(host, port)
    if manager.connect(username, **auth):
        manager.transfer_file(local_file, remote_path)
    manager.close()


if __name__ == "__main__":
    main()