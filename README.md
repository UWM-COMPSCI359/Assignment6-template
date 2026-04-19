# Programming Assignment 6

## Overview

In this programming assignment, you are going to complete the sixth step towards building our renderer: smooth shading! Additionally, you will also add support for rendering multiple objects and, if you wish, using multiple point light sources. The assignment requires three steps: 1) add the pre-calculation of vertex normals to the `Mesh` class, 2) implement `gouraud` and `phong` shaders in `Renderer.render()`, and 3) implement a z-buffer in your render loop.


## Instructions

The render loop function signature will not change for this assignment. However, two new render modes will be added: "gouraud" and "phong". When either of these is passed as the first argument to the render method, the renderer will produce a smooth shaded image. When "gouraud" is used, the render loop will calcuate the color at each vertex, and then interpolate those colors for each fragment. When "phong" is used, the normal vector used in the lighting calculations is interpolated from the face's vertex normals, and the lighting calculation is executed for each fragment. Specifically, the Blinn-Phong method should be implemented, in which the half vector H is used to compute the specular lighting component, instead of the Reflection vector R.

As with flat shading, phong shading should make use of the normal direction to cull back faces of each mesh. The depth value of each fragment should be caluclated and used for depth clipping, by only rendering surface points that are within the bounds of -1 and 1, i.e., between the near and far planes. You must also store this value in a z-buffer. The depth value should be interpolated along each fragment using barycentric coordinates and is used to check whether the current surface is occluded by a closer object or not. Your depth buffer should be initialized to be the same size as the screen, and you should skip rendering fragments where the z values are farther away from the camera than what currently stored in the buffer at that fragment location.

_Hint: When initializing the z-buffer, make sure to use a floating point number as a default value_

This assignment will only make use of visual checks to validate your solutions.


### Output

There is a total of 3 scripts that can be executed (including the extra credit script).

This is the expected output when `assignment5_gouraud.py` is run:

```bash
python assignment5_gouraud.py
```

Note the star-shaped pattern of the specular highlight that is a hallmark artifact of the gouraud shader.

![render](output_gouraud.png)

This is the expected output when `assignment5_phong.py` is run:

```bash
python assignment5_phong.py
```

![render](output_phong.png)

This is the expected output when `assignment5_depth.py` is run:

```bash
python assignment5_depth.py
```

![render](output_depth.png)

### Dependency Management
Each assignment will include a requirements.txt file that includes the python package requirements for the assignment. If you are using PyCharm it should automatically detect and install the dependencies when you create the virtual environment. Otherwise, [these instructions](https://www.jetbrains.com/help/pycharm/managing-dependencies.html#configure-requirements) will help you manually manage the requirements in PyCharm. If you are using something other than PyCharm, you can use the command line to manually install the packages from the requirements.txt file:

```bash
pip install -r requirements.txt
```

## Updates to the `Mesh` Class (in `mesh.py`)

### Exposed Members

#### `vertex_normals`
In order to smoothly interpolate between vertex normals, we need to compute the vertex normals when the mesh is instantiated. For each vertex, identify all faces that use that vertex, and calculate the average of their normals by summing them all together and normalizing the resulting vector. This average normal will be the vertex normal. Note that the indexing of vertex_normals and verts should be the same, that is that the vertex normal at vertex_normals[i] should be the vertex normal for the vertex at verts[i].


## Update to the `Renderer` class (in `renderer.py`)

### Updated Methods

#### `__init__(self, screen, camera, meshes, light)`
The class constructor takes a screen object (of type `Screen`), camera object (either of type `OrthoCamera` or `PerspectiveCamera`), a list of mesh objects (of type `Mesh`), and a light source (of type `PointLight`) and stores them. **The change here is that now a list of mesh objects is passed rather than a single mesh object**

#### `render(self, shading, bg_color, ambient_light)`
The method signature has not changed, but you should now support the following shaders:

- "silhouette"
- "barycentric" (optional)
- "flat"
- "depth" (optional)
- "gouraud"
- "phong"

Additionally, you should be now preserving fragment depth values in a z-buffer and using that to only render fragments that are closest to the camera.

_Hint: make sure that the vertex normals are converted to the correct coordinate space before doing the normal vector interpolation._


## Extra Credit (2 points)
Extra credit for this assignment will be to add another capability to the render loop. Specifically, you will add support in the render loop for multiple point light sources. This will require looping through all of the light sources for each lighting calculation (e.g., for each vertex when using gouraud shading) and mixing the colors. You should use additive mixing, where you simply add the color compoents and restrict the result to a value between `0.0` and `1.0`. The output should look like this:

```bash
python extracredit.py
```

![extra credit output](output_extracredit.png)



## Rubric
There are 20 points (22 with extra credit) for this assignment:
- *8 pts*: running `assignment5_gouraud.py` shows the expected image
- *8 pts*: running `assignment5_phong.py` shows the expected image
- *4 pts*: running `assignment5_depth.py` shows the expected image
