class Recipe:
    def __init__(self,recipe_id,preparation_timeline,name):
        self.recipe_id=recipe_id
        self._preparation_timeline=preparation_timeline
        self.name=name

    @property
    def preparation_timeline(self):
            return self._preparation_timeline

    @preparation_timeline.setter
    def preparation_timeline(self,value):
            if value<=0:
                raise ValueError("Preparation is to be greater than zero")

            self._preparation_timeline=value

    def to_dict(self):
        return  {
             "recipe_id":self.recipe_id,
             "name":self.name,
             "preparation_timeline":self._preparation_timeline
        
             }
        
        
        
                
    @classmethod
    def from_dict(cls,data):
        return cls(
            data["recipe_id"],
            
            data["preparation_timeline"],

            data["name"]
             )