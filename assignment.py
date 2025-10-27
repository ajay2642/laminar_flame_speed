import cantera as ct
import numpy as np
import matplotlib.pyplot as plt

phi =np.linspace(0.5,1.5,14)
flame_velocity =[]
for i in phi:
    gas = ct.Solution('gri30.yaml')
    fuel = 'H2:0.7 , CO2:0.3'
    oxidizer = 'O2:1 , N2:3.76'
    gas.TP = 298 , 101325
    gas.set_equivalence_ratio(i,fuel,oxidizer)
    
    w = 0.01
    flame1 = ct.FreeFlame(gas,width = w)
    flame1.set_refine_criteria(ratio = 2 ,slope = 0.5 , curve =0.1 )
    flame1.solve(loglevel =1 ,auto = True , refine_grid = True )
    flame_velocity.append(flame1.velocity[0]*100)
plt.figure(3)
plt.plot(phi , flame_velocity)
plt.title('laminar flame speed vs equivalence ratio')
plt.ylabel('laminar flame speed')
plt.xlabel('equivalence ratio(phi)')
plt.grid()
#-------------------------------------
gas = ct.Solution('gri30.yaml')
fuel = 'H2:0.7 , CO2:0.3'
oxidizer = 'O2:1 , N2:3.76'
gas.TP = 298 , 101325
gas.set_equivalence_ratio(1,fuel,oxidizer)

w = 0.01
flame = ct.FreeFlame(gas,width = w)
flame.set_refine_criteria(ratio = 2 ,slope = 0.5 , curve =0.1 )
flame.solve(loglevel =1 ,auto = True , refine_grid = True )
x = flame.grid
Temperature = flame.T
plt.figure(1,figsize = (10,4))
plt.subplot(1,3,1)
plt.plot(x,flame.X[gas.species_index('H')],label = "H")
plt.plot(x,flame.X[gas.species_index('OH')],label = "OH")
plt.plot(x,flame.X[gas.species_index('HO2')]*50,label = "HO2")
plt.plot(x,flame.X[gas.species_index('H2O2')]*100,label = "H2O2")
plt.xlim(0.026,0.03)
plt.title('Minor species')
plt.xlabel('x')
plt.legend()
#-----------------------------------------------
plt.subplot(1,3,2)
plt.plot(x,flame.X[gas.species_index('H2O')],label = "H2O")
plt.plot(x,flame.X[gas.species_index('O2')],label = "O2")
plt.plot(x,flame.X[gas.species_index('H2')],label = "H2")
plt.plot(x,flame.X[gas.species_index('CO')],label = "CO")
plt.plot(x,flame.X[gas.species_index('CO2')],label = "CO2")

plt.xlim(0.026,0.03)
plt.title('Major species')
plt.xlabel('x')

plt.legend()
#-----------------------------------------------------------
plt.subplot(1,3,3)
plt.plot(x,flame.heat_release_rate,label ='HRR')
plt.xlim(0.026,0.03)
plt.xlabel('x')
plt.title('Heat Release Rate')

plt.legend()
#--------------------------------------------------------
plt.figure(2,figsize = (8,4))
plt.subplot(1,2,1)
plt.plot(x,Temperature,label = 'Temperature')
plt.legend()
plt.xlabel('x')
plt.title('Temperature ')

plt.subplot(1,2,2)
plt.plot(x,flame.velocity,label = 'velocity')
plt.legend()
plt.xlabel('x')
plt.title('velocity')

plt.show()






