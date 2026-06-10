import os
import signal

# Fetch the current Python script's Process ID
current_pid = os.getpid()
print(f"My script's PID is: {current_pid}")

# Fetch parent process identifier
print(f"Parent PID: {os.getppid()}")

# Terminate a rogue target process safely on Unix/Linux systems
# os.kill(target_pid, signal.SIGTERM)
