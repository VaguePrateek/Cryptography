import hashlib
def has_file(file_path):
    has = hashlib.new('sha256')
    with open(file_path,"rb") as file:
        while True:
            chunk = file.read(1024)
            if chunk == b"":
                break
            has.update(chunk)
    return has.hexdigest()

def integrity(file1 , file2):
    has1 = has_file(file1)
    has2 = has_file(file2)
    print(f"Checking integrity between {file1} and {file2}")
    if has1 == has2 :
        return "File is Correct , No modification have been made."
    return "File has been modified and is unsafe"


if __name__ == "__main__":
    # print(f"SHA hash of file is: {has_file("venv\Sample_files\sample.txt")}")
    print(integrity("venv\Sample_files\sample.txt","venv\Sample_files\sample1.txt"))
    print(integrity("venv\Sample_files\sample.txt","venv\Sample_files\sample_ch.txt"))