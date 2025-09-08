import aiohttp
import asyncio
import time

class GitHubAPI:
    # In github_client.py
    import aiohttp
    import asyncio
    from exceptions import APIError, NotFoundError, RateLimitError # <-- Import exceptions

# ... (inside the GitHubAPI class)
    async def _request(self, method: str, endpoint: str, **kwargs) -> dict:
        """A private helper method to make requests."""
        try:
            async with self._session.request(method, endpoint, **kwargs) as response:
                if response.status == 404:
                    raise NotFoundError(f"Resource not found at endpoint: {endpoint}")

            # We will handle 429 RateLimitError in the next step

            response.raise_for_status()
            return await response.json()
        except aiohttp.ClientResponseError as e:
        # For other client errors, wrap them in our generic APIError
            raise APIError(f"HTTP Error: {e.status} - {e.message}") from e
    """A basic asynchronous client for the GitHub API."""
    BASE_URL = "https://api.github.com" # [cite: 63]

    def __init__(self, token: str):
        """Initializes the API client with a GitHub token."""
        self.token = token # [cite: 65]
        self._session = None
        self.rate_limit_remaining = 5000  # A safe default
        self.rate_limit_reset = 0  # A safe default
    async def __aenter__(self):
        """Async context manager entry.""" # [cite: 69]
        headers = {
            "Authorization": f"Bearer {self.token}", # [cite: 68]
            "Accept": "application/vnd.github.v3+json",
        }
        self._session = aiohttp.ClientSession(
            base_url=self.BASE_URL,
            headers=headers
        ) # [cite: 66, 67]
        return self # [cite: 70]

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Async context manager exit. Closes the session.""" # [cite: 71]
        await self._session.close()

    async def _request(self, method: str, endpoint: str, **kwargs) -> dict:
        """A private helper method to make requests.""" # [cite: 72]
        async with self._session.request(method, endpoint, **kwargs) as response: # [cite: 75]
            response.raise_for_status() # Raises an exception for 4xx/5xx responses
            return await response.json() # [cite: 82]

    async def get_user(self, username: str) -> dict:
        """Fetches a GitHub user's profile.""" # [cite: 83, 84]
        return await self._request("GET", f"/users/{username}") # [cite: 91]

# --- Usage Example ---
async def main():
    # Replace "your_github_token" with your actual GitHub Personal Access Token
    # You can generate one here: https://github.com/settings/tokens
    try:
        async with GitHubAPI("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") as api: # [cite: 111]
            user_data = await api.get_user("torvalds") # [cite: 112]
            print(f"Successfully fetched data for: {user_data['name']}")
            print(f"Bio: {user_data['bio']}")
    except aiohttp.ClientResponseError as e:
        print(f"Error: {e.status} - {e.message}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__": # [cite: 115]
    asyncio.run(main()) # [cite: 116]
async def _request(self, method: str, endpoint: str, **kwargs) -> dict:
    """A private helper method to make requests."""
    # Check if we need to wait for the rate limit to reset
    if self.rate_limit_remaining < 1:
        wait_time = self.rate_limit_reset - time.time()
        if wait_time > 0:
            print(f"Rate limit exceeded. Waiting for {wait_time:.2f} seconds.")
            await asyncio.sleep(wait_time)

    try:
        async with self._session.request(method, endpoint, **kwargs) as response:
            # Update rate limit data from headers [cite: 76]
            if "X-RateLimit-Remaining" in response.headers:
                self.rate_limit_remaining = int(response.headers["X-RateLimit-Remaining"]) # [cite: 77]
            if "X-RateLimit-Reset" in response.headers:
                self.rate_limit_reset = float(response.headers["X-RateLimit-Reset"]) # [cite: 78]

            if response.status == 404:
                raise NotFoundError(f"Resource not found at endpoint: {endpoint}")

            if response.status == 429: # [cite: 80]
                retry_after = float(response.headers.get("Retry-After", 60)) # [cite: 81]
                raise RateLimitError(f"Rate limit hit. Retry after {retry_after} seconds.")

            response.raise_for_status()
            return await response.json()
    except aiohttp.ClientResponseError as e:
        raise APIError(f"HTTP Error: {e.status} - {e.message}") from e
# In github_client.py, inside the GitHubAPI class
from typing import AsyncGenerator # <-- Add this import at the top

async def get_repos(self, username: str) -> AsyncGenerator[dict, None]:
    """Paginates through a user's repositories.""" # [cite: 92]
    page = 1 # [cite: 97]
    while True: # [cite: 98]
        params = {"page": page, "per_page": 100} # [cite: 103]
        try:
            data = await self._request(
                "GET",
                f"/users/{username}/repos", # [cite: 101]
                params=params
            )
            if not data: # [cite: 104]
                break # [cite: 105]

            for repo in data: # [cite: 106]
                yield repo # [cite: 107]

            page += 1 # [cite: 108]
        except NotFoundError:
            print(f"User '{username}' not found.")
            break
# In github_client.py
async def main():
    try:
        async with GitHubAPI("your_github_token") as api:
            # Fetch a single user
            user_data = await api.get_user("google")
            print(f"Successfully fetched data for: {user_data['name']}\n")

            # Paginate through all repositories
            print("Fetching repositories for 'google':")
            repo_count = 0
            async for repo in api.get_repos("google"): # [cite: 113]
                print(f"- {repo['name']}") # [cite: 114]
                repo_count += 1
            print(f"\nFound {repo_count} public repositories.")

    except (APIError, aiohttp.ClientError) as e:
        print(f"An API error occurred: {e}")