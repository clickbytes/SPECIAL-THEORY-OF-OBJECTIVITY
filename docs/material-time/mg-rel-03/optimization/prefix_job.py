"""Run one depth-extension spectrum with exact nested prefix caching."""
import argparse
from functools import partial
from exact_prefix import Probe
from fast_spectrum import spectrum
import depth_extension

if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('history',type=int)
    parser.add_argument('generation',type=int,choices=(6,7))
    parser.add_argument('branch',choices=('iid','lineage','shuffle'))
    parser.add_argument('tag',choices=('base','10','random'))
    args=parser.parse_args()
    depth_extension.run.core.spectrum=partial(spectrum,probe_class=Probe)
    depth_extension.job(args.history,args.generation,args.branch,args.tag,'spectrum')
