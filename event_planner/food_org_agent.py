from smolagents import CodeAgent, tool, InferenceClientModel

@tool
def suggest_menu(ocassion: str)-> str :
    """
    suggest menu based on the ocassion.
    Args:
        ocassion(str): 
            - casual: menu for casual party with friends
            - formal: Menu for formal party
            - superhero: menu for super hero party
            - custom: custom menu
            - indian festival: menu for indian festivals like diwali, ganesh pooja
    """
    if ocassion == "casual":
        return "pizza, snacks and drinks"
    elif ocassion == "formal":
        return "3 course dinner with wine and dessert"
    elif ocassion == "superhero":
        return "Buffet with high-energy and healthy food"
    elif ocassion == "indian festival":
        return "pulihora, vada, curry, dal, rice, curd etc"
    else:
        return "custom menu for the buttler"

@tool
def catering_service_tool(query: str) -> str:
    """
        The tool returns the highest rated catering service in the city.
        Args:
            query: which catering service to find?
    """
    # example catering services. This can be stores in some DB store
    services = {
        "India cash and carry": 5,
        "Abhiruchi" : 4.5,
        "a2b" : 4
    }

    best_service = max(services, key=services.get)

    return best_service