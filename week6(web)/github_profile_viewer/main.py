import requests

def get_username():
    while True:
        username=input("whats your username ? ").strip()
        if username:
            return username
        print("username can't be empty")
    
def build_url(username):
    base_url="https://api.github.com/users"
    user=username
    url=f"{base_url}/{user}"

    return url
    
     
def get_header():
    header={
        "Accept":"application/vnd.github+json"
    }
    return header


def fetch_profile(url,headers):
    try:
        response=requests.get(
            url,
            headers=headers,
            timeout=10
        )
        return response
    except requests.exceptions.Timeout:
        print("request timeout")
        return None

    except requests.exceptions.ConnectionError:
        print("connection error occurred")
        return None

    except requests.exceptions.RequestException as e:
        print(f"request error {e}")
        return None



def check_respnse(response):
    if response.status_code == 200:
        return True
    elif response.status_code == 404:
        print("user not found")
        return False
    elif response.status_code == 403:
        print("github access/rate limit issue")
        return False
    elif response.status_code == 401:
        print("Unauthorized")
        return False
    elif response.status_code == 500:
        print("internal server error")
        return False
    elif response.status_code == 502:
        print("bad gateway")
        return False
    elif response.status_code == 503:
        print("service unavailable")
        return False
    elif response.status_code == 504:
        print("gateway timeout")
        return False
    else:
        print("some error occurred")
        return False
    
        
def parse_profile(response):
    data=response.json()
    return data
def display_rate_limit(response):
    remaining=response.headers.get("X-RateLimit-Remaining")
    limit=response.headers.get("X-RateLimit-Limit")
    reset=response.headers.get("X-RateLimit-Reset")
    print(f"Rate Limit: {remaining}/{limit}")
    print(f"Reset Time: {reset}")

def display_profile(data):
    username=data.get("login")
    name=data.get("name") or "not provided"
    email=data.get("email") or "not provided"
    followers=data.get("followers") or "not provided"
    following=data.get("following") or "not provided"
    bio=data.get("bio") or "not provided"
    public_repos=data.get("public_repos") or "not provided"
    profile_url=data.get("html_url") or "not provided"
    created_at=data.get("created_at") or "not provided"
    updated_at=data.get("updated_at") or "not provided"
    

    print(f"Username: {username}")
    print(f"Name: {name}")
    print(f"Email: {email}")
    print(f"Followers: {followers}")
    print(f"Following: {following}")
    print(f"Bio: {bio}")
    print(f"Public Repos: {public_repos}")
    print(f"Profile URL: {profile_url}")
    print(f"Created At: {created_at}")
    print(f"Updated At: {updated_at}")

def main():
    username=get_username()
    url=build_url(username)
    header=get_header()
    response=fetch_profile(url,header)
   
    if response is None:
        return
    display_rate_limit(response)

    if check_respnse(response):

        data=parse_profile(response)
        display_profile(data)

if __name__ == "__main__":
    main()