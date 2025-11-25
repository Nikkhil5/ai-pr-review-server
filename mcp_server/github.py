import subprocess

def start_github_mcp_server():
    try:
        subprocess.Popen(["python", "-m", "mcp_server_git"])
        print("MCP GitHub server started successfully.")
    except Exception as e:
        print(f"Error starting MCP GitHub server: {e}")
