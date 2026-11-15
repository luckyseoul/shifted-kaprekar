"""Build a single-file, standard-library-only checker with all proof data."""
import base64,hashlib,io,textwrap,zipfile
from pathlib import Path

FILES=['multiplicity_map.py','verify_global_obstruction.py','verify_even_c1.py',
       'verify_odd_c1.py','verify_three_universal_cases.py','verify_small_widths.py','verify_complete_classification.py',
       'global-mod3-obstruction-certificate.json','even-c1-obstruction-certificate.json',
       'odd-c1-obstruction-certificate.json','compact-remaining-tail-cover.json',
       'remaining-finite-witnesses.json']

def main():
    b=io.BytesIO()
    with zipfile.ZipFile(b,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for file in FILES:z.writestr(file,Path(file).read_bytes())
    raw=b.getvalue();payload='\n'.join(textwrap.wrap(base64.b85encode(raw).decode(),100))
    script='''#!/usr/bin/env python3
"""Complete classification of decimal repdigit-shifted Kaprekar maps, n>=2.

Run: python3 standalone_results_verifier.py
No third-party packages or external input files. The embedded ZIP contains
the same readable modules and JSON certificates distributed beside this file.
All claims are rechecked, including the three complete positive graphs and
the exhaustive enumeration of the small widths n=1,...,4 for every shift.
The field expected_smt_queries is a count only; Z3 is not run here
(see audit_complete_smt.py).
"""
import base64,hashlib,io,json,os,sys,tempfile,zipfile

PAYLOAD = r"""\n'''+payload+'''\n"""
EXPECTED_SHA256 = "'''+hashlib.sha256(raw).hexdigest()+'''"

def main():
    if not __debug__:raise SystemExit('Run without -O')
    raw=base64.b85decode(''.join(PAYLOAD.split()))
    if hashlib.sha256(raw).hexdigest()!=EXPECTED_SHA256:
        raise ValueError('Embedded proof data checksum mismatch')
    old=os.getcwd()
    with tempfile.TemporaryDirectory(prefix='kaprekar-proof-') as directory:
        with zipfile.ZipFile(io.BytesIO(raw)) as archive:archive.extractall(directory)
        sys.path.insert(0,directory)
        try:
            os.chdir(directory)
            from verify_complete_classification import verify_all
            print(json.dumps(verify_all(),indent=2))
        finally:
            os.chdir(old);sys.path.pop(0)

if __name__=='__main__':main()
'''
    Path('standalone_results_verifier.py').write_text(script)
    print('Standalone checker bytes:',len(script.encode()))

if __name__=='__main__':main()
