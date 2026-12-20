"""Variant-only gate for the native motif birth assertion."""
import hashlib
import inspect
import textwrap

def install(mechanisms):
    method=mechanisms.TrackedGraph.verify
    source=textwrap.dedent(inspect.getsource(method))
    old_t="if dt == 2 and shared >= 2:"
    old_d="if dd == 2 and shared >= 2:"
    if source.count(old_t)!=1 or source.count(old_d)!=1:
        raise ValueError('native verifier changed; review variant correction')
    fixed=source.replace(old_t,"if dt == 2 and shared >= self.initial_n:").replace(old_d,"if dd == 2 and shared >= self.initial_n:")
    namespace={}
    exec(compile(fixed,method.__code__.co_filename+':variant-initial-vertex-validator','exec'),
         vars(mechanisms),namespace)
    variant=namespace['verify']

    def checked(self,detailed=True):
        if self.initial_n==2:
            return method(self,detailed)
        return variant(self,detailed)

    mechanisms.TrackedGraph.verify=checked
    return dict(native_verify_source_sha256=hashlib.sha256(source.encode()).hexdigest(),
                corrected_verify_source_sha256=hashlib.sha256(fixed.encode()).hexdigest(),
                initial_vertex_guard='shared >= self.initial_n',
                degree_weighted_total='legacy field retained; add initial line-degree total for variants')
