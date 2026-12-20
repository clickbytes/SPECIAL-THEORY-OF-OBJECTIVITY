import tempfile
from pivot import BlockReducer,Q
from stress import main

if __name__=='__main__':
    with tempfile.TemporaryDirectory() as temp:
        main({'v3':BlockReducer(Q/'elimination.cpp',temp)})
