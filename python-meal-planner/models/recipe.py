class Recipe:
    def __init__(self,recipe_id,preparation_timeline,name):
        self.recipe_id=recipe_id
        self._preparation_timeline=preparation_timeline
        self.name=name

        @property
        def prepartion_timeline(self):
            return self._preparation_timeline

        @preparation_timeline.settler
        def preparation_timeline(self,value):
            if value<=0:
                return ValueError("Preparation is to be greater than zero")

            self.preparation_timeline=value