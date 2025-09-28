import httpx
from httpx import AsyncClient
import asyncio



async def main():
    url = "http://localhost:5000/webhook-callback"
    
    retry = 3
    
    while retry:
        async with AsyncClient() as client:
            response = await client.post(url, json={"name": ("hook user".capitalize()), "age": 18})
        
        if response.is_success:
            print(response.json())
            break
        
        elif not response.is_success and retry: 
            # retry mechanism
            retry -= 1
            print("Retrying...!")
            continue
        print("The request has failed %s times. %s.", (retry, response.content))
        break

    # print(response.json())
    # print(response.status_code)

    # print(response.http_version)
    # print(response.reason_phrase == "OK")
    # print(response.url)
    # print(response.links)
    # print(response.is_success)
    # print(response.is_informational)
    # print(response.is_redirect)
    # print(response.is_server_error)
    

if __name__ == "__main__":
    asyncio.run(main())