# Simple GitHub MCP Server
This server uses the fast_mcp library to expose methods that interact with the GitHub API. It provides streaming HTTP responses for listing issues, pull requests, and files from a specified GitHub repository.

1. Installation
First, you need to install the required Python libraries.

```pip install fast_mcp aiohttp requests```

2. Configuration
Open the mcp_server.py file and modify the configuration section:

`GITHUB_OWNER`: The owner of the target repository (e.g., "facebook").

`GITHUB_REPO`: The name of the target repository (e.g., "react").

`GITHUB_TOKEN` (Optional but Recommended): To avoid hitting GitHub's API rate limits for unauthenticated requests, it's best to create a personal access token and assign its value to this variable. No special scopes are needed for this public-data example.

3. Running the Server
Once configured, you can start the server from your terminal:

```python mcp_server.py```

You should see the output: MCP server started on http://localhost:8080/mcp

4. Interacting with the Server
You can interact with the server using curl or any other HTTP client that supports streaming. The request is a JSON object specifying the method and params.

Example: List Issues

This command calls the git_list_issues method. The server will stream back each issue as a separate JSON object on a new line.

```
curl -N -X POST -H "Content-Type: application/json" \
  -d '{"method": "git_list_issues", "params": {"owner": "facebook", "repo": "react"}}' \
  http://localhost:8080/mcp
```

Example: List Pull Requests

This command calls the git_list_prs method.

```
curl -N -X POST -H "Content-Type: application/json" \
  -d '{"method": "git_list_prs"}' \
  http://localhost:8080/mcp
```  

(Note: This uses the default owner/repo configured in the script).

Example: List Files in the Root Directory

This command calls the git_list_files method to list files in the project's root.

```
curl -N -X POST -H "Content-Type: application/json" \
  -d '{"method": "git_list_files"}' \
  http://localhost:8080/mcp
```  

Example: List Files in a Subdirectory

To list files in a subdirectory, provide the path parameter.

```
curl -N -X POST -H "Content-Type: application/json" \
  -d '{"method": "git_list_files", "params": {"path": "packages"}}' \
  http://localhost:8080/mcp
```  
