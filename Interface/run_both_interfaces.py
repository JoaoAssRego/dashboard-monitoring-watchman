import subprocess
import sys

# Inicia ambas as aplicações
subprocess.Popen([sys.executable, "-m", "streamlit", "run", "Interfaces/dashboard.py", "--server.port", "8501"])
subprocess.Popen([sys.executable, "-m", "streamlit", "run", "Interfaces/detail_dashboard.py", "--server.port", "8502"])