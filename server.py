import os
import json
import requests
from fastmcp import FastMCP

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
HEADERS = {"Authorization": f"token {GITHUB_TOKEN}"} if GITHUB_TOKEN else {}

mcp = FastMCP("GitHubTools")

@mcp.tool()
def list_issues(owner: str, repo: str):
    """List issues on a GitHub project."""
    url = f"https://api.github.com/repos/{owner}/{repo}/issues"
    resp = requests.get(url, headers=HEADERS)
    if resp.status_code != 200:
        return f"Error: {resp.status_code} - {resp.text}"
    return json.dumps(resp.json())

@mcp.tool()
def list_pull_requests(owner: str, repo: str):
    """List pull requests on a GitHub project."""
    url = f"https://api.github.com/repos/{owner}/{repo}/pulls"
    resp = requests.get(url, headers=HEADERS)
    if resp.status_code != 200:
        return f"Error: {resp.status_code} - {resp.text}"
    return json.dumps(resp.json())

@mcp.tool()
def list_files(owner: str, repo: str, ref: str = "main"):
    """List files in a GitHub project at a given ref (branch/commit/SHA)."""
    url = f"https://api.github.com/repos/{owner}/{repo}/git/trees/{ref}?recursive=1"
    resp = requests.get(url, headers=HEADERS)
    if resp.status_code != 200:
        return f"Error: {resp.status_code} - {resp.text}"
    data = resp.json()
    files = data.get("tree", [])
    return json.dumps(files)

def run_server():
    transport = os.getenv("MCP_TRANSPORT", "streamable-http")
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", "8000"))
    mcp.run(transport=transport, host=host, port=port)

if __name__ == "__main__":
    run_server()