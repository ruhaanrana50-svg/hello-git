import math
g=9.81
#1.time period of a pendulum
length=1.5
period=2*math.pi*math.sqrt(length/g)

print(f"Time period of a pendulum with length {length}m is {period:.2f}s")
#2. projectile range
speed= 25
angle= 30
projectile_range=speed**2*math.sin(math.radians(2*angle)) /g
print(f"Projectile range is {projectile_range:.2f}m")

#3. FIxed deposit
principal=100000
rate=0.072
n=4
years=5
amount=principal*(1+rate/n)**(n*years)
print(f"Amount after {years} years is {amount:.2f} Rs")


#4 doubling time 
doubling_time=math.log(2)/rate
print(f"Doubling time is {doubling_time:.2f} years")