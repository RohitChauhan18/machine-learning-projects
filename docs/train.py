from pathlib import Path
import numpy as np,json
p=Path(__file__).resolve().parent
data=np.loadtxt(p.parent/'Banknote-classification/data_banknote_authentication.txt',delimiter=',')
data=np.unique(data,axis=0)
np.random.default_rng(42).shuffle(data)
test,train=np.split(data,[round(len(data)*.2)])
x,y=train[:,:4],train[:,4]
mu,sd=x.mean(0),x.std(0)
z=(x-mu)/sd
w=np.zeros(4)
b=0
for _ in range(5000):
    error=1/(1+np.exp(-(z@w+b)))-y
    w-=.3*(z.T@error)/len(x)
    b-=.3*error.mean()
bias=b-mu@(w/sd)
w=w/sd
right=int(((test[:,:4]@w+bias>=0)==test[:,4]).sum())
model=dict(weights=w.tolist(),bias=float(bias),samples=[test[test[:,4]==i][0,:4].tolist() for i in (0,1)],right=right,total=len(test),trained=len(train))
print(model)
(p/'model.js').write_text('const model = '+json.dumps(model)+';\n')
