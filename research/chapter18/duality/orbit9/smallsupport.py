from fixed import differences
from inputs import *


def narrow(E):
    # A one-dimensional kernel on a minimum labeled support.
    cols=(901,1265,1280,1288,1294,1298,1300,1303,1304)
    D=differences(E[:,:,cols],True)
    v=np.array([1,1,1,0,1,0,0,0,0])
    assert np.all(np.any((D-D[:,:1]*v)%3,axis=1))
    print('eight linear readings on the labeled nine-column example')
