from tavily import TavilyClient

from app.core.config import TAVILY_API_KEY

client = TavilyClient(api_key=TAVILY_API_KEY)


async def search_jobs(skills):

    query = f"""
    
    Find real remote jobs for:
    {", ".join(skills)}

    Focus on:
    - AI jobs
    - Software jobs
    - Remote opportunities
    - Internships
    """

    response = client.search(
        query=query,
        search_depth="advanced",
        max_results=5
    )

    jobs = []

    for result in response["results"]:

        jobs.append({
            "title": result.get("title"),
            "url": result.get("url"),
            "content": result.get("content")
        })

    return jobs