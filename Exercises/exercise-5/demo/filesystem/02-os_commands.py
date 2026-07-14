import subprocess

stdout = subprocess.Popen(['ls', '-l'], stdout=subprocess.PIPE).communicate()[0]
print(stdout)

stdout = subprocess.Popen(['python3', '../byts-vs-str/main.py'], stdout=subprocess.PIPE).communicate()[0]
print(stdout.decode())