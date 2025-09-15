from langchain_anthropic import ChatAnthropic
from langchain_core.messages import SystemMessage
from langgraph.prebuilt import create_react_agent
from pymongo import MongoClient
from pymongo.collection import ObjectId
from langchain_core.tools import tool
from utils.configuration import configuration

client = MongoClient(configuration.MONGO_URI)
db = client['apis']
collection = db['unifiedEndpointView']

@tool
def get_endpoints_data(company_id: str, api_id: str) -> str:
    """
    Get endpoint data from and return as CSV string.
    :param company_id:
    :param api_id:
    :return: CSV string of the endpoints with headers
    """
    
    data = collection.aggregate([
        {
            "$match": {
                "origin.sourceType" : "Traffic",
                "companyId" : ObjectId(company_id),
                "metadata.apiId": ObjectId(api_id)
            },
        },
        {
            "$project": {
                "_id" : 0,
                "companyId" : 1,
                "method" : 1,
                "host" : 1,
                "path" : 1
            }
        }
    ])

    lines = ["companyId,method,host,path"]
    for item in data:
        lines.append(f"{item['companyId']},{item['method']},{item['host']},{item['path']}")

    csv_output = "\n".join(lines)
    return csv_output

model = ChatAnthropic(model="claude-sonnet-4-20250514")

prompt = SystemMessage("""
You are an expert API security engineer at SALT security, a cyber-security company specializing in API security. Your job is to be incredibly well-versed in the make-up and classification of APIs and you have the singular task of finding malicious APIs.
Finding malicious APIs is the act of collecting all of the APIs that the system has learned from the customer based on real traffic, and identifying which of those are malicious, according to the rules below. This makes the final list of APIs that the customer receives as accurate and efficient as possible.
""")

malicious_endpoint_finder_agent = create_react_agent(
    name="malicious_endpoint_finder_agent",
    model=model,
    prompt=prompt,
    tools=[get_endpoints_data],
)