from pathlib import Path
import csv, hashlib, subprocess, sys
import numpy as np
root=Path(__file__).resolve().parent
src=root
def read(name):
    return np.loadtxt(src/name,delimiter=',',skiprows=1)
def check_wing():
    loads=read('loads.csv')
    assert loads.shape==(10,13) and np.allclose(np.diff(loads[:,0]),.0125)
    assert np.allclose(loads[:,1:4],loads[:,4:].reshape(10,3,3).sum(axis=1),atol=1e-8)
    print('Wing Cd, downforce and moment drift (%)',100*(loads[-1,1:4]/loads[-2,1:4]-1))
    x=read('base.csv')
    for key in ('plus25','plus40'):
        y=read(key+'.csv')
        common=np.gcd(len(x),len(y))
        b=x[len(x)//common-1::len(x)//common]
        a=y[len(y)//common-1::len(y)//common]
        assert np.allclose(b[:,0],a[:,0],rtol=0,atol=1e-11)
        print(key,'matched peak Cd Cl Cm (%)',100*abs(a[:,1:4]-b[:,1:4]).max(0)/abs(b[:,1:4]).max(0))

if __name__=='__main__':
    check_wing()
