from smolagents.tools import Tool

class SuperheroPartyThemeTool(Tool):

    def __init__(self, provider: str = "super hero party theme"):
        super().__init__()
 
    name = "super_hero_party_theme"
    description = """"
        This tool suggest a creative super hero theme based party.
        This returns a unique party theme idea. 
    """

    inputs = {
        "category" : {
            "type":"string",
            "description" : "Type of superhero party."
        }
    }

    output_type = "string"

    def forward(self, category: str):
        themes = {
            "classic heores" : "justice league gala",
            "villain masquerade" : "Gotham rogues'",
            "futuristic gotham" : "Neo gotham night"
        }
    
        return themes.get(category.lower(), "Theme party not found. Find listed ones")