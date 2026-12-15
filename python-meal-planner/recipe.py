class Recipe:
    def __init__(self,recipe_id,preparation_timeline,name):
        self.recipe_id=recipe_id
        self._preparation_timeline=preparation_timeline
        self.name=name

        @property
        def prepartion_timeline(self):
            return self._preparation_timeline