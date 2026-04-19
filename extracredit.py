import numpy as np

from mesh import Mesh
from camera import OrthoCamera
from screen import Screen
from renderer import Renderer
from light import PointLight

if __name__ == '__main__':
    screen = Screen(500, 500)

    camera = OrthoCamera(-1, 1, -1, 1, 1, 100)
    camera.transform.set_position(0, -5, 0)

    light_red = PointLight(150.0, np.array([1, 0.2, 0.2]))
    light_red.transform.set_position(4, -3, 6)

    light_blue = PointLight(150.0, np.array([0.2, 0.2, 1]))
    light_blue.transform.set_position(-4, -3, 6)

    diffuse_color = np.array([0.5, 0.5, 0.5])
    specular_color = np.array([1.0, 1.0, 1.0])
    kd = 1.0
    ks = 0.5
    ka = 0.2
    p = 500
    mesh = Mesh.from_stl("suzanne.stl", diffuse_color, specular_color, ka, kd, ks, p)
    mesh.transform.set_rotation(0, 0, 180)

    renderer = Renderer(screen, camera, [mesh], [light_red, light_blue])
    renderer.render("gouraud", np.array([30,30,30]), np.array([0.1, 0.1, 0.1]))

    screen.show()

