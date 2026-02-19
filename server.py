from mcp.server.fastmcp import FastMCP
import httpx


mcp=FastMCP("Crypto Price Server")


@mcp.tool()
async def get_crypto_price(coin_id:str)->str:
    """Get the current price of a cryptocurrency in USD.
    
    Args:
        coin_id: The CoinGecko coin id e.g bitcoin, ethereum, solana
    """
    url = f"https://api.coingecko.com/api/v3/simple/price"
    
    params = {
        "ids": coin_id,
        "vs_currencies": "usd"
    }

    async with httpx.AsyncClient() as client:
        response = await client.get(url, params=params)
        data = response.json()

    if coin_id not in data:
        return f"Error: Could not retrieve price for coin ID '{coin_id}'."
    price=data[coin_id]['usd']

    return f"The current price of {coin_id} is ${price:,}usd."

if __name__=="__main__":
    mcp.run(transport="stdio")