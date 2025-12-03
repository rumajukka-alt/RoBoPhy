import pyvista as pv
import time
import os
import sys

# Lisää src-kansio polkuun, jotta import toimii
base_path = os.path.dirname(os.path.abspath(__file__))
src_path = os.path.join(base_path, "src")
if src_path not in sys.path:
    sys.path.append(src_path)

from move import Mover  # nyt toimii riippumatta ajokansiosta

def get_asset_path(filename):
    """Hakee asset-tiedoston polun - toimii mistä tahansa hakemistosta ajettaessa"""
    base_path = os.path.dirname(os.path.abspath(__file__))
    asset_path = os.path.join(base_path, "assets", filename)
    
    if os.path.exists(asset_path):
        return asset_path
    
    if os.path.exists(filename):
        return filename
    
    raise FileNotFoundError(f"Asset-tiedostoa '{filename}' ei löydy: {asset_path}")

def main():
    mover = Mover(frames=100, duration=10, speed=20)

    mesh = pv.read(get_asset_path("RoBo.stl"))
 
    # Korjaa orientaatio tarvittaessa
    mesh.rotate_x(90, inplace=True)   # käännä X-akselin ympäri
    mesh.rotate_y(0, inplace=True)    # vaihtoehtoinen, jos Y on väärin
    mesh.rotate_z(-90, inplace=True)  # vaihtoehtoinen, jos Z on väärin

    components = mesh.connectivity()
    runko = components.threshold([1, 1], scalars="RegionId")
    puomi = components.threshold([0, 0], scalars="RegionId")

    # Luo plotteri ensin
    plotter = pv.Plotter()

    # Lisää taustakuva
    plotter.add_background_image(
        "C:/Users/rumaj/OneDrive/Documents/robot framework/RoBo/PhyRoBo/assets/background.jpg"
    )

    # Lisää mallin osat
    plotter.add_mesh(runko, color="gray", label="Runko")
    actor = plotter.add_mesh(puomi, color="red", label="Puomi")

    # Lisää simulaattorin nimi ja copyright
    plotter.add_title("PhyRoBo Simulator v1.0", font_size=12, color="black")
    plotter.add_text("© 2025 BigJ", position="lower_right", font_size=5, color="black")
 
    # Näytä akselit ikkunassa
    plotter.show_axes()
    
    running = {"status": True}

    def stop_callback():
        print("STOP painettu → simulaatio pysähtyy hallitusti.")
        running["status"] = False
        plotter.close()

    # Näppäimistöohjaus: paina 'q' lopettaaksesi
    plotter.add_key_event("q", stop_callback)

    plotter.show(interactive_update=True)

    while running["status"]:
        dz, direction, speed = mover.next()
        moved = puomi.copy()
        moved.translate([dz, 0, 0], inplace=True)
        actor.mapper.SetInputData(moved)
        plotter.update()
        time.sleep(mover.duration/mover.frames)

if __name__ == "__main__":
    main()
