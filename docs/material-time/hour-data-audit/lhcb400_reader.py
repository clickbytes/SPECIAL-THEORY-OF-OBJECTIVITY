"""Read legacy TPointsArray3D objects omitted from the ROOT streamer metadata.
Layout documented by ROOT TPointsArray3D custom Streamer (ROOT 3/6 docs).
This implementation is independent Python deserialization using uproot.
"""
import struct
import numpy as np
import uproot
class Model_TPointsArray3D_v1(uproot.model.VersionedModel):
    def read_members(self, chunk, cursor, context, file):
        if self.is_memberwise:
            raise ValueError('unsupported memberwise points')
        self._bases.append(uproot.models.TObject.Model_TObject.read(chunk,cursor,context,file,self._file,self._parent,concrete=self.concrete))
        n=cursor.field(chunk,struct.Struct('>i'),context)
        if not 0<=n<=100000:
            raise ValueError(f'invalid point count {n}')
        self._members['xyz']=cursor.array(chunk,3*n,np.dtype('>f4'),context).reshape(n,3)
        self._members['option']=cursor.string(chunk,context)
uproot.classes['TPointsArray3D']=Model_TPointsArray3D_v1
if __name__=='__main__':
    with uproot.open('lhcb400-1.root') as f:
        a=f['MCEvent/event'].array(entry_stop=1,library='np')
        print(type(a),type(a[0]),len(a[0])); print(a[0][0].all_members)
