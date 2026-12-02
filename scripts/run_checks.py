#!/usr/bin/env python3
"""Run local gates and report failure honestly; no deployment or UAT claim."""
import argparse,os,shutil,subprocess,sys
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('project');p.add_argument('--baseline',required=True);p.add_argument('--in-memory',action='store_true',help='Offline demo behavior only, not HTTP/deployment');a=p.parse_args();root=Path(a.project).resolve();here=Path(__file__).resolve().parent;env=os.environ.copy();env.setdefault('CHROMIUM_PATH',shutil.which('chromium') or '');checks=[('structural',[sys.executable,str(here/'check_project.py'),str(root),'--baseline',str(Path(a.baseline).resolve())]),('static-ui-hygiene',[sys.executable,str(root/'scripts'/'ui_quality_check.py'),str(root/'site'),'--fail-on','critical'])];checks += [(x,[sys.executable,str(root/'tests'/x)]) for x in (['test_design_tokens.py','test_in_memory.py','test_design_workbench_in_memory.py','test_ui_quality_check.py'] if a.in_memory else ['test_design_tokens.py','test_workflow.py','test_design.py','test_hub.py','test_design_workbench.py','test_design_workbench_in_memory.py','test_ui_quality_check.py'])];failed=[]
for name,cmd in checks:
 print('\nCHECK '+name,flush=True);ret=subprocess.run(cmd,env=env,cwd=root).returncode
 if ret:failed.append(name)
print('FAILED: '+', '.join(failed) if failed else 'Selected checks passed. Tailwind build, HTTP navigation (if in-memory), human UAT and deployment require separate evidence.');sys.exit(bool(failed))
