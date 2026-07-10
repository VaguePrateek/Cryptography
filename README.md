# 🔐 Cryptography Toolkit

A comprehensive Python-based cryptography toolkit for file integrity verification, encryption/decryption, and password management.

## 🚀 Features

### 🔐 File Integrity & Hashing
- **SHA-256 File Hashing** - Generate SHA-256 hashes for file integrity verification
- **File Integrity Checking** - Compare two files to detect tampering or corruption
- **Chunked Processing** - Efficiently handles large files using chunked reading

### 🔒 Symmetric Encryption (AES-GCM)
- **AES-256-GCM Encryption** - Authenticated encryption with associated data (AEAD)
- **Automatic Key Generation** - Cryptographically secure 256-bit keys
- **Nonce Management** - Secure 12-byte nonce generation per encryption
- **Authenticated Decryption** - Built-in integrity verification

### 🔐 Asymmetric Encryption (RSA)
- **RSA-2048 Encryption** - Asymmetric encryption with OAEP padding
- **OAEP Padding** - OAEP with SHA-256 for secure padding
- **Key Pair Generation** - Automatic RSA key pair generation (2048-bit)
- **Encryption/Decryption** - Public key encryption, private key decryption

### 🔐 Password Management
- **Password Strength Analysis** - Real-time password strength assessment
- **Strength Criteria** - Length, uppercase, lowercase, numbers, special characters
- **Strength Scoring** - Weak / Medium / Strong classification
- **Improvement Feedback** - Actionable suggestions for stronger passwords
- **Secure Password Hashing** - bcrypt with automatic salt generation
- **Secure Input** - Password input hidden from terminal

## 🛠 Installation

### Prerequisites
- Python 3.8+
- pip package manager

### Install Dependencies
```bash
pip install cryptography bcrypt
```

### Clone Repository
```bash
git clone https://github.com/yourusername/Cryptography.git
cd Cryptography
```

## 🚀 Usage

Run the main menu:
```bash
python main.py
```

### Menu Options

| Option | Feature | Description |
|--------|---------|-------------|
| 1 | **Hash File** | Generate SHA-256 hash of any file |
| 2 | **Check File Integrity** | Compare two files for integrity |
| 3 | **AES Encrypt/Decrypt** | Symmetric encryption with AES-256-GCM |
| 4 | **RSA Encrypt/Decrypt** | Asymmetric encryption with RSA-2048 |
| 5 | **Password Manager** | Strength check + bcrypt hashing |
| 0 | **Exit** | Exit the toolkit |

### Example Usage

#### File Hashing
```
Enter Choice[0-5]: 1
Enter File Path: venv/Sample_files/sample.txt
SHA Hash of File: a3f2b1c4d5e6f7890...
```

#### File Integrity Check
```
Enter Choice[0-5]: 2
Enter File1 Path: venv/Sample_files/sample.txt
Enter File2 Path: venv/Sample_files/sample1.txt
File is Correct, No modification have been made.
```

#### AES Encryption
```
Enter Choice[0-5]: 3
Enter a Message: Hello, World!
AES Key: a1b2c3d4e5f6...
AES Encrypted Message: c3d4e5f6a1b2...
AES Plain Message: Hello, World!
```

#### RSA Encryption
```
Enter Choice[0-5]: 4
Enter a Message: Secret Message
RSA Encrypted Message: 8f7e6d5c4b3a...
RSA Plain Message: Secret Message
```

#### Password Manager
```
Enter Choice[0-5]: 5
Enter Your Password: ********
Length of the Password: 12
Strength: Strong
Great password!
Hashed Password: b'$2b$12$...'
```

## 📁 Project Structure

```
Cryptography/
├── main.py                 # Main menu & CLI interface
├── Modules/
│   ├── __init__.py         # Module exports
│   ├── hash.py             # SHA-256 hashing & file integrity
│   ├── encryption.py       # AES-GCM & RSA encryption
│   ├── passstrength.py     # Password strength analysis
│   └── pass_proc.py        # bcrypt password hashing
├── venv/
│   └── Sample_files/       # Sample files for testing
│       ├── sample.txt
│       ├── sample1.txt
│       └── sample_ch.txt
└── README.md
```

## 🔧 Module Details

### `Modules/hash.py`
- `has_file(file_path)` - Returns SHA-256 hex digest
- `integrity(file1, file2)` - Compares two files, returns integrity status

### `Modules/encryption.py`
- `sym_aes(message)` - Returns (key_hex, ciphertext_hex, plaintext)
- `asym_rsa(message)` - Returns (ciphertext_hex, plaintext)

### `Modules/passstrength.py`
- `strength_check(password)` - Analyzes and prints strength + feedback

### `Modules/pass_proc.py`
- `has_pass(password)` - Returns bcrypt hash (bytes)

## 🔐 Security Features

| Feature | Implementation |
|---------|---------------|
| **Hashing** | SHA-256 (FIPS 180-4) |
| **Symmetric Encryption** | AES-256-GCM (AEAD) |
| **Asymmetric Encryption** | RSA-2048-OAEP-SHA256 |
| **Password Hashing** | bcrypt (cost factor 12) |
| **Random Generation** | `secrets` module (CSPRNG) |
| **Padding** | OAEP with SHA-256 |

## ⚠️ Security Considerations

- **Keys are not persisted** - AES keys and RSA key pairs are generated per-session
- **RSA key size** - Uses 2048-bit keys (consider 4096-bit for long-term security)
- **AES-GCM nonce** - 12-byte nonce generated per encryption (never reuse with same key)
- **Password hashing** - bcrypt with cost factor 12 (adjustable via `bcrypt.gensalt(rounds=N)`)
- **No key storage** - Keys displayed in hex for demo; production systems should use secure key management

## 📋 Requirements

```text
cryptography>=41.0.0
bcrypt>=4.0.0
```

Install with:
```bash
pip install -r requirements.txt
```

## 🧪 Sample Files

The `venv/Sample_files/` directory contains test files:
- `sample.txt` - Original file
- `sample1.txt` - Identical copy (integrity check passes)
- `sample_ch.txt` - Modified version (integrity check fails)

## 📝 Usage Examples (Programmatic)

```python
from Modules.hash import has_file, integrity
from Modules.encryption import sym_aes, asym_rsa
from Modules.passstrength import strength_check
from Modules.pass_proc import has_pass

# Hash a file
hash_val = has_file("document.pdf")

# Check integrity
result = integrity("original.txt", "backup.txt")

# AES encryption
key, cipher, plain = sym_aes("Secret message")

# RSA encryption
cipher, plain = asym_rsa("Secret message")

# Password strength
strength_check("MyStr0ng!Pass")

# Password hashing
hashed = has_pass("MyStr0ng!Pass")
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ⚠️ Disclaimer

This toolkit is for **educational and demonstration purposes**. For production cryptographic implementations:
- Use established libraries (cryptography, libsodium)
- Implement proper key management (HSM, KMS)
- Follow key rotation policies
- Conduct security audits
- Comply with relevant standards (FIPS, GDPR, etc.)

## 👤 Author

**Prateek** - CyberSecurity Enthusiast

---

⭐ **Star this repo if you find it useful!**