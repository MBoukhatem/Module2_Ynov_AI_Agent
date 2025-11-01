import subprocess
import sys
import io
import os

# Configure l'encodage UTF-8 pour la console Windows
if sys.platform == "win32":
    os.system("chcp 65001 >nul")
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
    sys.stdin.reconfigure(encoding='utf-8')

def reactive_agent(prompt):
    r = subprocess.run(["ollama","run","mistral",prompt],capture_output=True,text=True,encoding='utf-8',errors='replace')
    return r.stdout.strip()

while True:
    q=input("Vous : ")
    if q.lower() in ["quit","exit"]:break
    print("Agent :",reactive_agent(q))