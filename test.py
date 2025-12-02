import pyvista as pv
import time
import os
from src.move import Mover

def get_asset_path(filename):
    """Hakee asset-tiedoston polun"""
    base_path = os.path.dirname(os.path.abspath(__file__))
    asset_path = os.path.join(base_path, "assets", filename)
    
    if os.path.exists(asset_path):
        return asset_path
    
    if os.path.exists(filename):
        return filename
    
    raise FileNotFoundError(f"Asset-tiedostoa '{filename}' ei löydy: {asset_path}")

def run_simulation(mover):
    mesh = pv.read(get_asset_path("RoBo.stl"))
    components = mesh.connectivity()

    runko = components.threshold([1, 1], scalars="RegionId")
    puomi = components.threshold([0, 0], scalars="RegionId")

    plotter = pv.Plotter()
    plotter.add_mesh(runko, color="gray", label="Runko")
    actor = plotter.add_mesh(puomi, color="red", label="Puomi")

    plotter.show(interactive_update=True)

    while True:
        try:
            dz, direction, speed = mover.next()
            moved = puomi.copy()
            moved.translate([0, 0, dz], inplace=True)
            actor.mapper.SetInputData(moved)
            plotter.update()
            time.sleep(mover.duration/mover.frames)
        except KeyboardInterrupt:
            break

    plotter.show(interactive_update=False)

if __name__ == "__main__":
    mover = Mover(frames=100, duration=10, speed=20)
    run_simulation(mover)
