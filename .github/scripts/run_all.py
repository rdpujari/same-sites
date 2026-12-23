"""Run every check that `python verify.py` runs, without stopping at the first failure. Used by CI only.
The list comes from verify.py itself. Checks in MACHINE_DEPENDENT are reported but do not fail the run."""
import ast,os,subprocess,sys,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
# These compare rebuilt floating-point results byte for byte, so the last digits can differ on another machine.
# On GitHub's Windows machine both differ. Rebuilt on Linux, the largest difference was below 2e-14.
MACHINE_DEPENDENT={'studies/evidence-118/verify.py','studies/convergence-118/verify.py'}
runs=next(ast.literal_eval(n.value) for n in ast.parse((ROOT/'verify.py').read_text(encoding='utf-8')).body
          if isinstance(n,ast.Assign) and getattr(n.targets[0],'id','')=='QUICK')
rows=[];bad=0
for k,(flag,script,*args) in enumerate(runs,1):
    t=time.time()
    r=subprocess.run([sys.executable,flag,'-B',str(ROOT/script),*args],cwd=ROOT,capture_output=True,text=True,encoding='utf-8',errors='replace')
    soft=script in MACHINE_DEPENDENT
    word='ok' if r.returncode==0 else 'differs here (not blocking)' if soft else 'FAILED'
    bad+=r.returncode!=0 and not soft
    rows.append(f'| `{script}` | {word} | {time.time()-t:.0f} s |')
    print(f'[{k}/{len(runs)}] {script}  {word}  {time.time()-t:.0f} s',flush=True)
    if r.returncode:
        print(r.stdout[-1500:]);print(r.stderr[-1500:],flush=True)
        if soft:print(f'::warning title={script}::Rebuilt bytes differ on this machine, see the log.',flush=True)
summary=os.environ.get('GITHUB_STEP_SUMMARY')
if summary:
    with open(summary,'a',encoding='utf-8') as f:f.write('| Check | Result | Time |\n|---|---|---|\n'+'\n'.join(rows)+'\n')
print(f'{len(runs)-bad} of {len(runs)} checks passed or are machine-dependent.')
sys.exit(1 if bad else 0)
