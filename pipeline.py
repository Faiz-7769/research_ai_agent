from agents import build_search_agent,build_read_agent,writer_chain,critic_chain
from rich import print

def research_pipeline(topic: str)-> dict:
    state = {}

    #search agent working
    print("\n"+"="*50)
    print("step 1-  search agent is working...")
    print("="*50)

    search_agent = build_search_agent()
    search_result = search_agent.invoke({
    "messages": [("user",f"Find recent ,reliable and detailed information about: {topic}")]
    })

    state["search_result"] = search_result["messages"][-2].content

    #read agent working'
    print("\n"+"="*50)
    print("step 2-  read agent is working...")
    print("="*50)

    read_agent = build_read_agent()
    read_result = read_agent.invoke({
        "messages": [("user",f"Based on the following search results about '{topic}', "
        f"pick the most relevant URL and scrape it for deeper content.\n\n"
        f"Search Results:\n{state['search_result'][:800]}"
        )]
    })

    state["read_result"] = read_result["messages"][-1].content

    print("\nScraped content: \n ",state["read_result"])


    # writer chain working
    print("\n"+"="*50)
    print("step 3-  writer chain is working...")
    print("="*50)

    research_combined = (f"Search Results:\n{state['search_result']}\n\n"
                         f"Detailed Scraped Content: \n {state['read_result']}")
    report = writer_chain.invoke({
        "topic": topic,
        "research": research_combined
    })

    state["report"] = report
    print("\n Final Report:\n", state["report"])

    # critic chain working
    print("\n"+"="*50)
    print("step 3-  critic chain is working...")
    print("="*50)

    feedback = critic_chain.invoke({
        "report": state["report"]
    })
    state["feedback"] = feedback
    print("\n Critic Report:\n", state["feedback"])

    return state

if __name__=="__main__":
    topic = input("Enter a research topic: ")
    research_pipeline(topic)