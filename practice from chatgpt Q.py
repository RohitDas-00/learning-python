# =============================================================================
# #QUESTION- FIND V in parabolic curve
# =============================================================================
'''u=int(input("put the value of initial velocity of the ball- "))
g=9.8
vf=[]
for t in range(0,10):
    v=u-(g*t)
    t=t+1
    v=round(v,2) # i used this to round off the value of v to 2 decimal places
    vf.append(["time-"+str(t),"velocity-"+str(v)])
print(vf)'''

#QUESTION - t for max h
import numpy as np

u = 20
g = 9.8

he = []
theta = 0
prev_h = -1   # initialize with impossible small value

while True:
    theta_rad = np.radians(theta)
    h = u**2 * (np.sin(theta_rad))**2 / (2*g)

    # Stop if height starts decreasing
    if h < prev_h:
        break

    he.append(h)
    prev_h = h
    theta += 1   # small step for better resolution

print("Maximum height =", prev_h)
print("Angle at maximum ≈", theta - 1)