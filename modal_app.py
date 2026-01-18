import subprocess

import modal

app = modal.App("mcp-webwatch")

image = (
    modal.Image.debian_slim(python_version="3.11")
    .pip_install_from_requirements("requirements.txt")
    .add_local_file("server.py", remote_path="/root/server.py")
)


@app.function(image=image)
@modal.web_server(8000, label="mcp-webwatch")
def serve():
    # Start FastMCP in SSE mode on port 8000 (Modal will expose this port).
    subprocess.Popen(
        "fastmcp run /root/server.py --transport sse --port 8000",
        shell=True,
    )
