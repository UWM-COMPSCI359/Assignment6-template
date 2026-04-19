import numpy as np

from screen import Screen
from camera import PerspectiveCamera,OrthoCamera
from mesh import Mesh
from renderer import Renderer
from light import PointLight



if __name__ == '__main__':
    screen = Screen(500,500)

    camera = PerspectiveCamera(-1, 1, -1, 1, 1, 100)
    camera.transform.set_position(0, -5, 0)

    light = PointLight(50.0, np.array([1, 1, 1]))
    light.transform.set_position(5, -5, 3)

    diffuse_color = np.array([1.0, 0.0, 0.7])
    specular_color = np.array([1.0, 1.0, 1.0])
    kd = 1.0
    ks = 0.25
    ka = 0.2
    p = 50
    mesh_1 = Mesh.from_stl("unit_sphere.stl", diffuse_color, specular_color, ka, kd, ks, p)
    mesh_1.transform.set_position(-1, -1, 0)

    diffuse_color = np.array([1.0, 0.5, 0.2])
    specular_color = np.array([1.0, 1.0, 1.0])
    kd = 1.0
    ks = 0.25
    ka = 0.2
    p = 50
    mesh_2 = Mesh.from_stl("unit_cube.stl", diffuse_color, specular_color, ka, kd, ks, p)
    mesh_2.transform.set_position(1, 1, 0)
    
    diffuse_color = np.array([0.0, 0.5, 1.0])
    specular_color = np.array([1.0, 1.0, 1.0])
    kd = 1.0
    ks = 0.25
    ka = 0.2
    p = 50
    mesh_3 = Mesh.from_stl("suzanne.stl", diffuse_color, specular_color, ka, kd, ks, p)
    mesh_3.transform.set_rotation(0, 0, 180)

    renderer = Renderer(screen, camera, [mesh_1, mesh_2, mesh_3], light)
    renderer.render("phong",[80,80,80], [0.2, 0.2, 0.2])

    screen.show()
