import numpy as np
import matplotlib.pyplot as plt
# Crear figura 3D
fig = plt.figure(figsize=(10,8))
ax = fig.add_subplot(111, projection='3d')
# Valores de x y del ángulo de rotación
x = np.linspace(0, 2, 80)
theta = np.linspace(0, 2*np.pi, 80)
X, Theta = np.meshgrid(x, theta)
# Radios
R = 5 - X**2      # Radio exterior
r = np.ones_like(X)   # Radio interior (=1)
# ==========================
# Superficie exterior
# ==========================
Y_ext = -1 + R*np.cos(Theta)
Z_ext = R*np.sin(Theta)
ax.plot_surface(
    X, Y_ext, Z_ext,
    color='royalblue',
    alpha=0.7,
    edgecolor='none'
)
# ==========================
# Superficie interior
# ==========================
Y_int = -1 + r*np.cos(Theta)
Z_int = r*np.sin(Theta)
ax.plot_surface(
    X, Y_int, Z_int,
    color='orange',
    alpha=0.7,
    edgecolor='none'
)
# ==========================
# Disco frontal (x = 0)
# ==========================
rr = np.linspace(1, 5, 60)
RR, TT = np.meshgrid(rr, theta)
X0 = np.zeros_like(RR)
Y0 = -1 + RR*np.cos(TT)
Z0 = RR*np.sin(TT)
ax.plot_surface(
    X0, Y0, Z0,
    color='lightgreen',
    alpha=0.6,
    edgecolor='none'
)
# ==========================
# Disco trasero (x = 2)
# ==========================
X2 = np.full_like(RR, 2)
ax.plot_surface(
    X2, Y0, Z0,
    color='lightgreen',
    alpha=0.6,
    edgecolor='none'
)
# Etiquetas
ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_zlabel('z')
ax.set_title('Sólido de revolución\nRotación alrededor de y = -1')
# Mejor proporción
ax.set_box_aspect([2,6,6])
plt.show()