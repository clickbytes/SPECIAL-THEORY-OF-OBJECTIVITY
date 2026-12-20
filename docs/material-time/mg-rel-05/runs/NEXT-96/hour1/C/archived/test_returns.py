"""Small analytical controls independent of REC05 scores."""
import numpy as np
from returns import A, TIMES, evaluate, matrix, optimum, references


def test_spectral_fixture_match():
    assert len(references())==4


def test_k2():
    y,_ = evaluate(matrix(2,np.array([[0,1]])),np.array([0]))
    y = y.reshape(3,-1)
    np.testing.assert_allclose(y[0],(1+np.exp(-2*TIMES))/2,atol=1e-13)
    np.testing.assert_allclose(y[1],.5,atol=1e-13)
    np.testing.assert_allclose(y[2],(1+np.cos(np.sqrt(2)*TIMES))/2,atol=1e-13)


def test_ties_and_nonidentification():
    x = np.ones((16,2,len(A),4))
    row = optimum(x,x[:,:,0])
    assert row['factor']==1 and not row['identified']
    x[:,:,20] = 2
    assert optimum(x,x[:,:,0])['factor']==.975


def test_second_order_graph_dependence():
    s = matrix(3,np.array([[0,1],[1,2]])).toarray()
    lap = np.eye(3)-s
    np.testing.assert_allclose(np.diag(lap),1)
    np.testing.assert_allclose(np.diag(lap@lap),[1.5,2,1.5])


def test_scored_g3_wave_and_transform_identities():
    import csv
    import json
    from returns import HERE,BASE
    with (HERE/'predictions.csv').open() as f:
        rows = [r for r in csv.DictReader(f) if r['g']=='3' and r['process']=='wave']
    train = json.loads((HERE/'training.json').read_text())
    residuals,target = [],[]
    with np.load(BASE/'snapshots.npz',allow_pickle=False) as archive:
        for h in range(17,33):
            ids = train['sources'][str(h)]
            for root in (0,1):
                subset = [r for r in rows if int(r['history'])==h and int(r['root'])==root]
                t = np.array([int(r['tick']) for r in subset])
                assert t.tolist()==[2,4,6,8]
                values = {}
                for arm in ('local','far'):
                    edges = archive[f'h{h}_r{root}_g3_{arm}_passive_edges']
                    lap = np.eye(174)-matrix(174,edges).toarray()
                    vals,u = np.linalg.eigh(lap)
                    vals = np.maximum(vals,0)
                    weights = (u[ids]**2).mean(axis=0)
                    alpha = 1.025 if arm=='local' else 1.
                    values[arm] = np.cos(np.outer(alpha*t,np.sqrt(vals)))@weights
                    if h==17:
                        # E[R(Poisson(2t))] and normal average of signed wave at t=2.
                        p = np.exp(-4)
                        mixture = 0.
                        for j in range(50):
                            mixture += p*((1-vals/2)**j@weights)
                            p *= 4/(j+1)
                        heat = np.exp(-2*vals)@weights
                        x,w = np.polynomial.hermite.hermgauss(40)
                        wave = w@np.cos(np.outer(x*np.sqrt(8),np.sqrt(vals)))@weights/np.sqrt(np.pi)
                        np.testing.assert_allclose([mixture,wave],heat,atol=1e-12,rtol=0)
                residual = values['local']-values['far']
                np.testing.assert_allclose(residual,[float(r['residual_common']) for r in subset],
                                           atol=1e-12,rtol=0)
                residuals.extend(residual)
                target.extend(values['far'])
    loss = np.linalg.norm(residuals)/np.linalg.norm(target)
    result = json.loads((HERE/'scores.json').read_text())['results']['3']['wave_common']['estimate']
    np.testing.assert_allclose(loss,result,atol=1e-12,rtol=0)
