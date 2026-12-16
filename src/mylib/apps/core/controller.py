"""
CONTROLLER

Connects widgets, model and view. Common to all apps.
The model needs params and compute(); the view comes from BaseView.
"""
from functools import partial
from mylib.config import SEED

class Controller:
    def __init__(self, model, view):
        self.model, self.view = model, view
        self.values = {p.name: p.init for p in model.params}
        self.seed = SEED
        view.build(model.params)
        for name, slider in view.sliders.items():
            slider.on_changed(partial(self.on_change, name))
        view.button.on_clicked(self.on_seed)
        self.refresh()

    def on_change(self, name, value):
        self.values[name] = value
        self.refresh()

    def on_seed(self, _):
        self.seed += 1
        self.refresh()

    def refresh(self):
        self.view.draw(self.model.compute(seed=self.seed, **self.values))
        self.view.fig.canvas.draw_idle()