from smolagents import DuckDuckGoSearchTool, CodeAgent, InferenceClientModel
from hf_agentcourse.smolagent.event_planner.food_org_agent import suggest_menu
from hf_agentcourse.smolagent.event_planner.food_org_agent import catering_service_tool
from hf_agentcourse.smolagent.event_planner.SuperheroPartyThemeTool import SuperheroPartyThemeTool
from hf_agentcourse.web_search.web_search_tool import visit_webpage

agent = CodeAgent(tools=[DuckDuckGoSearchTool(), suggest_menu, SuperheroPartyThemeTool(), catering_service_tool, visit_webpage],
                 model=InferenceClientModel(), max_steps=5, verbosity_level = 2
                 )

result = agent.run("""organize a party for my my sons birthday aged 13 with good mix of Indian and continental food and with nice music and dance.
                   Provide the response in JSON format
                   {
                        "party name":"Team lunch",
                        "party venue":"fremont",
                        {
                            "music":"indian music",
                            "dance":"kathakali",
                            "food"
                                {
                                    "drinks":"coke, water, rasna",
                                    "food":"pulihora, etc",
                                    "dessert":"fruits, etc"
                                }
                            }
                    }
                   Food should have atleast 15 varieties, drinks 4, dessert 5
                   suggest few games to engage kids. Party should be 5 hours. Provide hour by hour schedule
                   Also explain me which websites your searched, why and how you came up with this plan? Donot hullicinate. 
                   You can take google's help to find good catering service or find from the internal database, which best suits the party.
                   Suggest the best catering provider and reason why you choose a caterer, with address, website link and ratings
                   If you dont know, say don't know
                   """)

print (result)