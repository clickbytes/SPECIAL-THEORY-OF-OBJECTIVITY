"""Experimental v3, local symmetric permutations and 2x2 pivot blocks."""
from pathlib import Path
from guard import GuardedReducer,Q,Reducer


class BlockReducer(GuardedReducer):
    def __init__(self,path,temp):
        if Path(path).resolve()!=(Q/'elimination.cpp').resolve():
            raise ValueError('Unexpected template')
        template = Path(path).read_text()
        start = template.index('        // Eliminate internal vertices')
        end = template.index('        const Terminal reduced',start)
        code = Path(__file__).with_name('pivots.inc').read_text()
        src = Path(temp)/'block.cpp'
        src.write_text(template[:start]+code+template[end:])
        Reducer.__init__(self,src,temp)
        self.guard_reasons = {'pivot':0,'reduced':0}
