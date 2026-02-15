# =============================================================================
# importing numpy library
# =============================================================================
import numpy as np

#given data
speed=np.array([1.8,2.0,1.9,2.1,2.3,2.2,1.7,2.0,2.4,2.6])
threshold_speed=2

#new variable
max_speed=speed[speed>threshold_speed]
varience=np.var(speed)

#PRINTING OUTPUT
print("the average speed of penguin-",np.mean(speed),"m/s")
print("the maximum speed of the penguin-",np.max(speed),"m/s")
print("the minimum speed of the penguin-",np.min(speed),"m/s")
print("the speed which are greater then the threshold value-",max_speed)
print("number of fast divers-",len(max_speed))
print("the varience in their speed-",varience)
