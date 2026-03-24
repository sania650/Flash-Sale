import asyncio
import httpx
import random

async def send_request(client, product_id):
    
    await asyncio.sleep(random.uniform(0, 0.3))
    url = f"http://127.0.0.1:8000/api/purchase/{product_id}/"
    try:
        response = await client.post(url)
        return {"id": product_id, "status": response.status_code}
    except Exception:
        return {"id": product_id, "status": 500}

async def main():
    
    product_ids = [1,2, 3, 4]
    
    async with httpx.AsyncClient() as client:
        
        tasks = [send_request(client, random.choice(product_ids)) for _ in range(100)]
        results = await asyncio.gather(*tasks)
        
    
    for pid in product_ids:
        success = len([r for r in results if r['id'] == pid and r['status'] == 200])
        failed = len([r for r in results if r['id'] == pid and r['status'] == 409])
        print(f"Product {pid}: Successes: {success} | Failed: {failed}")

if __name__ == "__main__":
    asyncio.run(main())