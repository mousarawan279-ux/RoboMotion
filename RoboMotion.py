#!/usr/bin/env python
# coding: utf-8

# In[1]:


get_ipython().system('pip install numpy matplotlib ipywidgets')


# In[2]:


import numpy as np
import matplotlib.pyplot as plt
import ipywidgets as widgets

print("RoboMotion is ready!")
print("NumPy version:", np.__version__)


# In[22]:


# Programming Language: Python
# Forward Kinematics - Cartesian Robot

import numpy as np

# Robot position
px = 3
py = 4
pz = 7

# Transformation Matrix
T = np.array([
    [1, 0, 0, px],
    [0, 1, 0, py],
    [0, 0, 1, pz],
    [0, 0, 0, 1]
])

print("Cartesian Robot")
print("--------")
print("X Position:", px)
print("Y Position:", py)
print("Z Position:", pz)

print("\nTransformation Matrix:")
print(T)


# In[23]:


# 3D Visualization of Cartesian Robot

import matplotlib.pyplot as plt

fig = plt.figure(figsize=(9, 6))
ax = fig.add_subplot(111, projection='3d')

# Draw coordinate axes
ax.quiver(0, 0, 0, 3, 0, 0, color='red', label='X Axis')
ax.quiver(0, 0, 0, 0, 4, 0, color='green', label='Y Axis')
ax.quiver(0, 0, 0, 0, 0, 7, color='blue', label='Z Axis')

# Robot position
ax.scatter(px, py, pz, color='purple', s=150, label='Robot Hand')

# Connect origin to robot hand
ax.plot([0, px], [0, py], [0, pz], linewidth=3)

ax.set_xlabel('X Position')
ax.set_ylabel('Y Position')
ax.set_zlabel('Z Position')

ax.set_title('RoboMotion - Cartesian Robot')

ax.legend()
plt.show()


# In[24]:


# Programming Language: Python
# Forward Kinematics - Cylindrical Robot

import numpy as np

# Robot parameters
r = 5
alpha = 53.13
z = 7

# Convert angle to radians
theta = np.radians(alpha)

# Calculate Cartesian coordinates
x = r * np.cos(theta)
y = r * np.sin(theta)

# Display results
print("CYLINDRICAL ROBOT")
print("-------")

print("Radius:", r)
print("Angle:", alpha)
print("Height:", z)

print("\nRobot Position:")
print("X =", round(x, 3))
print("Y =", round(y, 3))
print("Z =", z)

# Transformation Matrix
T = np.array([
    [np.cos(theta), -np.sin(theta), 0, x],
    [np.sin(theta),  np.cos(theta), 0, y],
    [0, 0, 1, z],
    [0, 0, 0, 1]
])

print("\nTransformation Matrix:")
print(np.round(T, 3))


# In[25]:


# Programming Language: Python
# Forward Kinematics - Spherical Robot

import numpy as np

# Robot parameters
r = 8.6
beta = 35.5
gamma = 53.1

# Convert degrees to radians
b = np.radians(beta)
g = np.radians(gamma)

# Calculate Cartesian coordinates
x = r * np.sin(b) * np.cos(g)
y = r * np.sin(b) * np.sin(g)
z = r * np.cos(b)

print("SPHERICAL ROBOT")
print("-------")

print("Radius:", r)
print("Beta:", beta)
print("Gamma:", gamma)

print("\nRobot Position:")
print("X =", round(x, 3))
print("Y =", round(y, 3))
print("Z =", round(z, 3))


# In[26]:


fig = plt.figure(figsize=(9, 6))
ax = fig.add_subplot(111, projection='3d')

ax.scatter(x, y, z, color='purple', s=150)

ax.plot([0, x], [0, y], [0, z], linewidth=3)

ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")

ax.set_title("RoboMotion - Spherical Robot")

plt.show()


# In[27]:


# Programming Language: Python
# Inverse Kinematics - Cartesian Robot

# Desired position
x = 3
y = 4
z = 7

# Calculate robot parameters
px = x
py = y
pz = z

print("CARTESIAN INVERSE KINEMATICS")
print("--------")

print("Desired Position:")
print("X =", x)
print("Y =", y)
print("Z =", z)

print("\nRequired Robot Parameters:")
print("px =", px)
print("py =", py)
print("pz =", pz)


# In[28]:


# Inverse Kinematics - Cylindrical Robot

import numpy as np

# Desired position
x = 3
y = 4
z = 7

# Calculate parameters
r = np.sqrt(x**2 + y**2)
alpha = np.degrees(np.arctan2(y, x))
height = z

print("CYLINDRICAL INVERSE KINEMATICS")
print("------------")

print("Radius =", round(r, 3))
print("Alpha =", round(alpha, 3))
print("Height =", height)


# In[29]:


# Programming Language: Python
# Inverse Kinematics - Spherical Robot

import numpy as np

# Desired position
x = 3
y = 4
z = 7

# Calculate spherical parameters
r = np.sqrt(x**2 + y**2 + z**2)

beta = np.degrees(np.arccos(z / r))

gamma = np.degrees(np.arctan2(y, x))

print("SPHERICAL INVERSE KINEMATICS")
print("-------------")

print("Radius =", round(r, 3))
print("Beta =", round(beta, 3))
print("Gamma =", round(gamma, 3))


# In[30]:


# Programming Language: Python
# Roll, Pitch, Yaw Rotation Matrix

import numpy as np

roll = 30
pitch = 45
yaw = 60

# Convert to radians
r = np.radians(roll)
p = np.radians(pitch)
y = np.radians(yaw)

# Rotation Matrix
R = np.array([
    [np.cos(r)*np.cos(p),
     np.cos(r)*np.sin(p)*np.sin(y)-np.sin(r)*np.cos(y),
     np.cos(r)*np.sin(p)*np.cos(y)+np.sin(r)*np.sin(y)],

    [np.sin(r)*np.cos(p),
     np.sin(r)*np.sin(p)*np.sin(y)+np.cos(r)*np.cos(y),
     np.sin(r)*np.sin(p)*np.cos(y)-np.cos(r)*np.sin(y)],

    [-np.sin(p),
     np.cos(p)*np.sin(y),
     np.cos(p)*np.cos(y)]
])

print("RPY ROTATION MATRIX")
print(np.round(R, 4))


# In[31]:


# Programming Language: Python
# Euler Angles - Robotics

import numpy as np

# Euler angles in degrees
phi = 30
theta = 45
psi = 60

# Convert to radians
p = np.radians(phi)
t = np.radians(theta)
s = np.radians(psi)

# Calculate trigonometric values
cp, sp = np.cos(p), np.sin(p)
ct, st = np.cos(t), np.sin(t)
cs, ss = np.cos(s), np.sin(s)

# Euler Rotation Matrix
R_euler = np.array([
    [cp*ct*cs-sp*ss, -cp*ct*ss-sp*cs, cp*st],
    [sp*ct*cs+cp*ss, -sp*ct*ss+cp*cs, sp*st],
    [-st*cs, st*ss, ct]
])

print("EULER ANGLES")
print("----------")

print("Phi:", phi)
print("Theta:", theta)
print("Psi:", psi)

print("\nRotation Matrix:")
print(np.round(R_euler, 4))


# In[32]:


# Check Rotation Matrix

print("Determinant:", round(np.linalg.det(R_euler), 4))

print("\nOrthogonal Matrix Check:")
print(np.round(R_euler @ R_euler.T, 4))


# In[33]:


# Programming Language: Python
# Project: RoboMotion - Interactive Robotics Simulator

import numpy as np
import matplotlib.pyplot as plt
import ipywidgets as widgets
from IPython.display import display, HTML, clear_output

#  DESIGN 

display(HTML("""
<style>
.jp-Notebook {
    background: #fff9fd !important;
}
.widget-label {
    color: #71456f !important;
    font-weight: bold !important;
}
.robomotion-header {
    background: linear-gradient(125deg,#f7c8e0,#e5d5ff,#c9e4ff);
    border-radius: 25px;
    padding: 35px;
    text-align: center;
    margin-bottom: 20px;
    box-shadow: 0 8px 25px rgba(190,140,200,.18);
}
.robomotion-header h1 {
    color: #663d70;
    font-size: 42px;
    margin: 0;
}
.robomotion-header p {
    color: #805c85;
    font-size: 16px;
}
.section-title {
    color: #a65c91;
    font-size: 19px;
    font-weight: bold;
    padding: 12px 0;
}
.info-card {
    background: white;
    border: 1px solid #f1d5eb;
    border-radius: 18px;
    padding: 18px;
    text-align: center;
    min-width: 130px;
    box-shadow: 0 4px 12px rgba(180,120,170,.10);
}
.info-card h2 {
    color: #a65c91;
    margin: 5px;
}
.info-card p {
    color: #987b9a;
    margin: 3px;
}
</style>

<div class="robomotion-header">
    <div style="font-size:35px;">✧ ♡ ✧</div>
    <h1>RoboMotion</h1>
    <p>SMART ROBOTICS KINEMATICS SIMULATOR</p>
    <p>Explore the Motion • Calculate the Position • Visualize the Robot</p>
    <div style="color:#805c85;">✦ CARTESIAN &nbsp; ✦ CYLINDRICAL &nbsp; ✦ SPHERICAL</div>
</div>

<div style="text-align:center;color:#a65c91;font-size:14px;">
    YOUR INTERACTIVE ROBOTICS EXPERIENCE
</div>
"""))

#  CONTROLS 

robot = widgets.ToggleButtons(
    options=[
        ('♡ Cartesian', 'Cartesian'),
        ('✧ Cylindrical', 'Cylindrical'),
        ('☆ Spherical', 'Spherical')
    ],
    value='Cartesian',
    button_style='',
    layout=widgets.Layout(width='100%')
)

operation = widgets.ToggleButtons(
    options=[
        ('Forward Kinematics', 'Forward'),
        ('Inverse Kinematics', 'Inverse')
    ],
    value='Forward',
    layout=widgets.Layout(width='100%')
)

v1 = widgets.FloatText(value=3, layout=widgets.Layout(width='220px'))
v2 = widgets.FloatText(value=4, layout=widgets.Layout(width='220px'))
v3 = widgets.FloatText(value=7, layout=widgets.Layout(width='220px'))

l1 = widgets.HTML()
l2 = widgets.HTML()
l3 = widgets.HTML()

def update_labels(change=None):
    if operation.value == 'Inverse':
        labels = ['X Position', 'Y Position', 'Z Position']
    elif robot.value == 'Cartesian':
        labels = ['X Position', 'Y Position', 'Z Position']
    elif robot.value == 'Cylindrical':
        labels = ['Radius (r)', 'Angle Alpha (°)', 'Height (z)']
    else:
        labels = ['Radius (r)', 'Angle Beta (°)', 'Angle Gamma (°)']

    for label, value in zip([l1, l2, l3], labels):
        label.value = f"<b style='color:#8e568d'>{value}</b>"

robot.observe(update_labels, names='value')
operation.observe(update_labels, names='value')
update_labels()

# BUTTON 

calculate_btn = widgets.Button(
    description='✧  RUN SIMULATION  ✧',
    button_style='',
    layout=widgets.Layout(width='100%', height='48px')
)

display(HTML("""
<style>
#robomotion-run button {
    background: linear-gradient(90deg,#d98bbd,#ad91db) !important;
    color: white !important;
    border: none !important;
    border-radius: 13px !important;
    font-weight: bold !important;
    font-size: 15px !important;
}
</style>
"""))

calculate_btn.add_class('robomotion-button')

output = widgets.Output()

#  CALCULATIONS 

def simulate(button):
    with output:
        clear_output(wait=True)

        a, b, c = v1.value, v2.value, v3.value

        try:
            if operation.value == 'Forward':

                if robot.value == 'Cartesian':
                    x, y, z = a, b, c

                elif robot.value == 'Cylindrical':
                    angle = np.radians(b)
                    x = a * np.cos(angle)
                    y = a * np.sin(angle)
                    z = c

                else:
                    beta = np.radians(b)
                    gamma = np.radians(c)

                    x = a * np.sin(beta) * np.cos(gamma)
                    y = a * np.sin(beta) * np.sin(gamma)
                    z = a * np.cos(beta)

            else:
                x, y, z = a, b, c

                if robot.value == 'Cartesian':
                    a, b, c = x, y, z

                elif robot.value == 'Cylindrical':
                    a = np.sqrt(x**2 + y**2)
                    b = np.degrees(np.arctan2(y, x))
                    c = z

                else:
                    a = np.sqrt(x**2 + y**2 + z**2)
                    b = np.degrees(np.arccos(z/a)) if a != 0 else 0
                    c = np.degrees(np.arctan2(y, x))

            # Results dashboard
            display(HTML(f"""
            <div style="background:linear-gradient(110deg,#fce4f1,#eee5ff);
                        padding:22px;border-radius:20px;text-align:center;">
                <h2 style="color:#814c87;margin:0;">♡ Simulation Results ♡</h2>
                <p style="color:#916c91;">Your robot has been calculated successfully</p>
            </div>
            """))

            cards = widgets.HBox([
                widgets.HTML(f"""
                <div class="info-card">
                    <p>X POSITION</p><h2>{x:.3f}</h2>
                </div>"""),
                widgets.HTML(f"""
                <div class="info-card">
                    <p>Y POSITION</p><h2>{y:.3f}</h2>
                </div>"""),
                widgets.HTML(f"""
                <div class="info-card">
                    <p>Z POSITION</p><h2>{z:.3f}</h2>
                </div>""")
            ], layout=widgets.Layout(
                justify_content='space-around',
                width='100%'
            ))

            display(cards)

            print(f"\nRobot Model: {robot.value}")
            print(f"Operation: {operation.value} Kinematics")

            if operation.value == 'Inverse':
                print("\nCalculated Robot Parameters:")
                print(f"Parameter 1: {a:.3f}")
                print(f"Parameter 2: {b:.3f}")
                print(f"Parameter 3: {c:.3f}")

            # 3D Visualization
            fig = plt.figure(figsize=(9, 6))
            ax = fig.add_subplot(111, projection='3d')

            ax.plot([0, x], [0, y], [0, z],
                    linewidth=5, color='#bd83c9',
                    label='Robot Arm')

            ax.scatter(0, 0, 0, color='#8e65b5',
                       s=150, label='Robot Base')

            ax.scatter(x, y, z, color='#ed83bd',
                       s=220, label='End Effector')

            ax.set_xlabel('X Axis')
            ax.set_ylabel('Y Axis')
            ax.set_zlabel('Z Axis')

            ax.set_title('ROBOT 3D MOTION',
                         fontsize=15, color='#965b9c')

            ax.legend()
            ax.grid(alpha=0.25)

            plt.tight_layout()
            plt.show()

            display(HTML("""
            <div style="background:#fce8f4;padding:15px;
                        border-radius:15px;text-align:center;
                        color:#965b9c;font-weight:bold;">
                ✧ SIMULATION COMPLETED SUCCESSFULLY ✧
            </div>
            """))

        except Exception as e:
            print("Error:", e)

calculate_btn.on_click(simulate)

# MAIN DASHBOARD 

display(HTML("<div class='section-title'>✿ 01 — SELECT ROBOT MODEL</div>"))
display(robot)

display(HTML("<div class='section-title'>✿ 02 — SELECT KINEMATICS MODE</div>"))
display(operation)

display(HTML("<div class='section-title'>✿ 03 — ENTER PARAMETERS</div>"))

inputs = widgets.VBox([
    widgets.HBox([l1, v1]),
    widgets.HBox([l2, v2]),
    widgets.HBox([l3, v3])
])

display(inputs)

display(HTML("<br>"))
display(calculate_btn)
display(HTML("<br>"))
display(output)


# In[ ]:





# In[ ]:




