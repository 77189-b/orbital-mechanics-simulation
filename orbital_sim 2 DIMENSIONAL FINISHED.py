import numpy as np
import matplotlib.pyplot as plt

# Earth's gravitational parameter (m^3/s^2)
MU = 3.986e14

# Earth's radius in meters (6,371 km)
R_EARTH = 6.371e6

def orbit_radius(a, e, theta):
    """
    Kepler's 1st Law: r = a(1 - e^2) / (1 + e * cos(theta))
    
    Parameters:
        a     = semi-major axis (meters) — the average orbital radius
        e     = eccentricity (0 = circle, closer to 1 = more stretched)
        theta = angle in radians (0 = periapsis, pi = apoapsis)
    
    Returns:
        r = distance from Earth's center to satellite (meters)
    """
    r = a * (1 - e**2) / (1 + e * np.cos(theta))
    return r

# --- TEST YOUR FUNCTION ---
# At theta=0 (periapsis) with a=7e6, e=0.5 you should get ~3,500,000
print(orbit_radius(15e6, 0.5, 0))

theta = np.linspace(0, 2 * np.pi, 1000)
r = orbit_radius(7e6, 0.5, theta)
print(r)
x = r * np.cos(theta)
y = r * np.sin(theta)
fig, ax = plt.subplots(figsize=(8, 8))
ax.set_facecolor('black')
ax.plot(x, y, color='cyan')
earth = plt.Circle((0, 0), R_EARTH * .3, color='dodgerblue')
ax.add_patch(earth)
ax.set_aspect('equal')
plt.show()
plt.axis('equal')
plt.show()
period = 2 * np.pi * np.sqrt(15e6**3 / MU)
print(f"Orbital period: {period/60:.1f} minutes")
print(f"Periapsis altitude: {(orbit_radius(15e6, 0.5, 0) - R_EARTH)/1000:.0f} km")
print(f"Apoapsis altitude: {(orbit_radius(15e6, 0.5, np.pi) - R_EARTH)/1000:.0f} km")
print('jk')