import json,math,numpy as np
b=np.array([.5,.7]);g=1/np.sqrt(1-b*b);dg=np.log(g[1]/g[0]);d=1/((221/1.302)*g);loss=1/270;rows=[]
for m in [.001,.003,.01,.03,.05,.1]:
 for pat in ['same_positive','same_negative','opposite_ascending','opposite_descending']:
  mult={'same_positive':[m,m],'same_negative':[-m,-m],'opposite_ascending':[-m,m],'opposite_descending':[m,-m]}[pat];estimated=d+np.array(mult)*loss;k=float(np.log(estimated[0]/estimated[1])/dg);rows.append(dict(loss_mismatch_fraction=m,pattern=pat,k_expected_infinite_data=k,bias=k-1))
print(json.dumps(dict(results=rows,notes=['Assumes ground loss known precisely but upper state loss differs.','Opposite speed-dependent losses generate finite bias even with arbitrarily many ions.']),indent=2))
