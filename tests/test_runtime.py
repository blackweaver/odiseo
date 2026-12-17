"""Integración con proveedores simulados. No realiza llamadas a servicios reales."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

PROJECT = Path(__file__).resolve().parents[1]
MOCK = r'''#!/usr/bin/env python3
import json, os, re, sys
from pathlib import Path
prompt=sys.argv[-1]
paths=json.loads(re.search(r'## Rutas de ejecución\n```json\n(.*?)\n```',prompt,re.S).group(1))
record={'provider':Path(sys.argv[0]).name,'args':sys.argv[1:-1],'prompt':prompt,'paths':paths}
with open(os.environ['ODISEO_TEST_CAPTURE'],'a') as handle:
    handle.write(json.dumps(record)+'\n')
mode=os.environ.get('ODISEO_TEST_MODE','ok')
if mode=='exit':
    sys.exit(7)
task=paths['task']
if mode!='no-report':
    Path(paths['report']).write_text('# Informe real del mock\n\nVerificación sintética del runtime.\n')
if task=='planning':
    Path(paths['plan']).write_text('# PLAN DEL MOCK\n\nREQ-001\n'+paths['report']+'\n')
elif task in ['test','testing','playwright-debug']:
    Path(paths['evidence']).write_text('# Evidencia del mock\n\nCaso sintético ejecutado.\n'+paths['report']+'\n')
elif task in ['review','audit','suggestions']:
    Path(paths['review']).write_text('# Revisión del mock\n\nHallazgos y evidencia sintéticos.\n')
elif task not in ['chat','explain','commit','pr']:
    Path(paths['codeDirectory'],'implemented.txt').write_text('Implementado por '+task+'\n')
if paths.get('html') and mode!='no-html':
    html=Path(paths['html'])
    if mode=='invalid-html':
        html.write_text('No es un documento HTML completo.')
    else:
        html.write_text('<!doctype html><html><head><title>Plan</title></head><body>'
                        '<nav><a href="#features">Features</a></nav><section id="features">'
                        '<h1>REQ-001</h1></section><script>/* interacción sintética */</script>'
                        '<footer>'+paths['report']+'</footer></body></html>')
if mode=='test-artifacts':
    directory=Path(paths['codeDirectory'],'test-results')
    directory.mkdir(exist_ok=True)
    (directory/'result.json').write_text('{\"passed\":true}')
    cache=Path(paths['codeDirectory'],'.pytest_cache')
    cache.mkdir(exist_ok=True)
    (cache/'status').write_text('cache')
if mode=='change-code':
    app=Path(paths['project'],'frontend/app.js')
    app.write_text(app.read_text()+'\n// cambio no autorizado\n')
if mode=='change-plan':
    Path(paths['plan']).write_text('Cambio no autorizado al plan aprobado.\n')
if mode=='change-contract':
    spec=Path(paths['project'],'stages/05-specification/SPECIFICATION.md')
    spec.write_text(spec.read_text()+'\nContrato modificado por el mock.\n')
if task in ['test','testing','playwright-debug']:
    outcome='changes_requested' if mode=='changes' else 'passed'
elif task in ['review','audit','suggestions']:
    outcome='changes_requested' if mode=='changes' else 'ready_for_human_review'
else:
    outcome='completed'
if mode!='no-result':
    Path(paths['resultFile']).write_text(json.dumps({'outcome':outcome,'summary':'Ejecución sintética'}))
'''


class RuntimeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='odiseo runtime test ')
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)/'proyecto con espacios'
        self.root.mkdir()
        for directory in ['.agents','scripts','templates']:
            shutil.copytree(PROJECT/directory, self.root/directory)
        shutil.copytree(self.root/'templates/stages',self.root/'stages')
        shutil.copy2(self.root/'templates/odiseo.settings.json',self.root/'odiseo.settings.json')
        shutil.copy2(PROJECT/'odiseo.py',self.root/'odiseo.py')
        shutil.copy2(PROJECT/'AGENTS.md',self.root/'AGENTS.md')
        shutil.copy2(PROJECT/'.gitignore',self.root/'.gitignore')
        for layer in ['frontend','backend']:
            (self.root/layer).mkdir()
            (self.root/layer/'app.js').write_text('const value = "SOURCE_'+layer.upper()+'";\n')
        subprocess.run([sys.executable,str(self.root/'scripts/init_private.py')],check=True,capture_output=True)
        self.bin = Path(self.temp.name)/'mock bin'
        self.bin.mkdir()
        for name in ['codex','claude','copilot','cursor-agent']:
            file=self.bin/name
            file.write_text(MOCK)
            file.chmod(0o755)
        self.adapters={name:[sys.executable,str(self.bin/name)]
                       for name in ['codex','claude','copilot','cursor-agent']}
        providers=self.root/'.ai-private/config/providers.json'
        provider_data=json.loads(providers.read_text())
        provider_data['adapters']=self.adapters
        providers.write_text(json.dumps(provider_data))
        self.capture=Path(self.temp.name)/'provider-calls.jsonl'
        self.environment=dict(os.environ,PATH=str(self.bin)+os.pathsep+os.environ.get('PATH',''),
                              ODISEO_TEST_CAPTURE=str(self.capture))
        self.environment.pop('ODISEO_PROJECT_ROOT',None)
        self.environment.pop('ODISEO_TEST_MODE',None)

    def data(self):
        return json.loads((self.root/'odiseo.settings.json').read_text())

    def control(self,*arguments):
        result=subprocess.run([sys.executable,'-B',str(self.root/'scripts/workflow.py'),*arguments],
                              cwd=self.root,text=True,capture_output=True)
        self.assertEqual(result.returncode,0,result.stdout+result.stderr)

    def approve_specification(self):
        for name in ['analysis','requirements','design','architecture','specification']:
            item=self.data()['stages'][name]
            mother=self.root/item['directory']/item['output']
            mother.write_text('---\nstage: '+name+'\nstatus: pending\nversion: 0.1.0\n---\n\n# '+name+'\n\nCONTRACT_'+name.upper()+' REQ-001\n')
            self.control('state',name,'in_progress')
            self.control('state',name,'in_review')
            self.control('approve',name,'--by','Responsable de prueba')

    def approve_plan(self):
        self.control('state','frontend','planning','--execution')
        (self.root/'.ai-private/planning/frontend/PLAN.md').write_text('# PLAN APROBADO CORRECTO\n\nREQ-001\n')
        self.control('state','frontend','plan_review','--execution')
        self.control('approve-plan','frontend','--execution','--by','Responsable de prueba')

    def invoke(self,*arguments,success=True,mode=None,cwd=None):
        environment=dict(self.environment)
        if mode:
            environment['ODISEO_TEST_MODE']=mode
        result=subprocess.run([sys.executable,str(self.root/'odiseo.py'),*arguments],cwd=cwd or self.root,
                              env=environment,text=True,capture_output=True)
        if success:
            self.assertEqual(result.returncode,0,result.stdout+result.stderr)
        else:
            self.assertNotEqual(result.returncode,0,result.stdout+result.stderr)
        return result

    def calls(self):
        return [json.loads(line) for line in self.capture.read_text().splitlines()] if self.capture.exists() else []

    def provider_config(self,value):
        value=dict(value)
        value['adapters']={**self.adapters,**value.get('adapters',{})}
        (self.root/'.ai-private/config/providers.json').write_text(json.dumps(value))

    def test_every_engineering_task_blocks_before_provider_when_specification_is_pending(self):
        before=(self.root/'odiseo.settings.json').read_bytes()
        for task in ['planning','feature','fix','debug','refactor','lint','types','playwright-test',
                     'test','testing','playwright-debug','review','audit','suggestions']:
            with self.subTest(task=task):
                self.invoke('codex',task,'frontend','Ticket 01234',success=False)
        self.assertEqual(self.calls(),[])
        self.assertEqual(before,(self.root/'odiseo.settings.json').read_bytes())

    def test_dry_run_uses_configured_context_and_prompts_without_writing(self):
        self.approve_specification()
        prompt=self.root/'.ai-private/prompts/PLANNING.md'
        prompt.write_text(prompt.read_text()+'\nCUSTOM_PLANNING_PROMPT\n')
        before={str(p.relative_to(self.root)):hashlib.sha256(p.read_bytes()).hexdigest()
                for p in self.root.rglob('*') if p.is_file()}
        result=self.invoke('--dry-run','--model','example-model','codex','planning','frontend','Ticket con espacios')
        self.assertIn('CUSTOM_PLANNING_PROMPT',result.stdout)
        self.assertIn('CONTRACT_SPECIFICATION',result.stdout)
        self.assertIn('CONTRACT_REQUIREMENTS',result.stdout)
        self.assertIn('CONTRACT_DESIGN',result.stdout)
        self.assertIn('example-model',result.stdout)
        self.assertEqual(self.calls(),[])
        after={str(p.relative_to(self.root)):hashlib.sha256(p.read_bytes()).hexdigest()
               for p in self.root.rglob('*') if p.is_file()}
        self.assertEqual(before,after)

    def project_hashes(self):
        return {str(p.relative_to(self.root)):hashlib.sha256(p.read_bytes()).hexdigest()
                for p in self.root.rglob('*') if p.is_file()}

    def test_dry_alias_previews_pending_stages_without_mutating_any_project_file(self):
        before=self.project_hashes()
        result=self.invoke('codex','--dry','planning','frontend','Inspeccionar planning')
        self.assertIn('Comando:',result.stdout)
        self.assertIn('specification',result.stdout)
        self.assertIn('pending',result.stdout)
        self.assertIn('La ejecución real se bloquearía',result.stdout)
        self.assertIn('ODISEO:PENDING',result.stdout)
        self.assertEqual(self.calls(),[])
        self.assertEqual(before,self.project_hashes())
        self.invoke('codex','planning','frontend','Ejecución real',success=False)
        self.assertEqual(before,self.project_hashes())

    def test_dry_without_task_lists_commands(self):
        before=self.project_hashes()
        result=self.invoke('codex','--dry')
        self.assertIn('odiseo codex --dry planning <capa>',result.stdout)
        self.assertIn('odiseo codex --dry feature <capa>',result.stdout)
        self.invoke('--dry')
        self.assertEqual(self.calls(),[])
        self.assertEqual(before,self.project_hashes())

    def test_dry_feature_can_preview_missing_plan_and_pending_approvals(self):
        (self.root/'.ai-private/planning/frontend/PLAN.md').unlink()
        before=self.project_hashes()
        result=self.invoke('codex','feature','frontend','Inspeccionar feature','--dry-run')
        self.assertIn('Archivo todavía inexistente:',result.stdout)
        self.assertIn('PLAN.md',result.stdout)
        self.assertIn('Comando:',result.stdout)
        self.assertEqual(before,self.project_hashes())
        self.assertEqual(self.calls(),[])

    def test_dry_reports_changed_approved_documents_without_treating_them_as_valid(self):
        self.approve_specification()
        item=self.data()['stages']['specification']
        mother=self.root/item['directory']/item['output']
        mother.write_text(mother.read_text()+'\nBORRADOR_POSTERIOR\n')
        before=self.project_hashes()
        result=self.invoke('codex','--dry','planning','frontend','Inspeccionar cambios')
        self.assertIn('BORRADOR_POSTERIOR',result.stdout)
        self.assertIn('Aprobación no vigente',result.stdout)
        self.assertEqual(before,self.project_hashes())
        self.assertEqual(self.calls(),[])
        self.invoke('codex','planning','frontend','Ejecutar cambios',success=False)

    def test_dry_preview_does_not_require_provider_installed(self):
        self.approve_specification()
        self.provider_config({'adapters':{'codex':['odiseo-command-not-installed']}})
        before=self.project_hashes()
        result=self.invoke('codex','--dry','planning','frontend','Inspeccionar comando')
        self.assertIn('odiseo-command-not-installed',result.stdout)
        self.assertIn('Ejecutable no disponible',result.stdout)
        self.assertEqual(before,self.project_hashes())
        self.assertEqual(self.calls(),[])
        self.invoke('codex','planning','frontend','Ejecutar',success=False)

    def test_dry_auto_provider_can_remain_unconfigured(self):
        before=self.project_hashes()
        result=self.invoke('auto','--dry','planning','frontend','Inspeccionar')
        self.assertIn('<proveedor sin configurar>',result.stdout)
        self.assertEqual(before,self.project_hashes())
        self.assertEqual(self.calls(),[])

    def test_dry_can_show_pending_prompt_without_silent_execution_fallback(self):
        (self.root/'.ai-private/prompts/PLANNING.md').unlink()
        (self.root/'templates/ai-private/prompts/PLANNING.md').unlink()
        before=self.project_hashes()
        result=self.invoke('codex','--dry','planning','frontend','Inspeccionar')
        self.assertIn('Archivo todavía inexistente:',result.stdout)
        self.assertIn('prompts/PLANNING.md',result.stdout)
        self.assertEqual(before,self.project_hashes())
        self.assertEqual(self.calls(),[])

    def test_dry_still_validates_layer_syntax(self):
        before=self.project_hashes()
        self.invoke('codex','--dry','planning','layer-does-not-exist','Inspeccionar',success=False)
        self.assertEqual(before,self.project_hashes())
        self.assertEqual(self.calls(),[])

    def test_all_providers_write_the_canonical_plan_and_stop_for_human_review(self):
        self.approve_specification()
        for provider in ['codex','claude','copilot','cursor']:
            with self.subTest(provider=provider):
                if self.data()['execution']['frontend']['status']=='plan_review':
                    self.control('state','frontend','planning','--execution')
                self.invoke(provider,'planning','frontend','Preparar REQ-001')
                state=self.data()['execution']['frontend']
                self.assertEqual(state['status'],'plan_review')
                self.assertIsNone(state['planApproval'])
                self.assertIsNone(state['approval'])
                self.assertIn('PLAN DEL MOCK',(self.root/state['planFile']).read_text())
                self.assertTrue((self.root/state['planFile']).with_suffix('.html').is_file())
        self.assertEqual(len(self.calls()),4)
        self.assertEqual(len(list((self.root/'.ai-private/sessions').glob('*.json'))),4)
        self.assertEqual(len(list((self.root/'.ai-private/metrics').glob('*.json'))),4)
        self.assertFalse((self.root/'.ai-private/PLANNING.md').exists())

    def test_feature_uses_approved_plan_local_prompt_and_selected_layer_sources(self):
        self.approve_specification()
        self.approve_plan()
        (self.root/'.ai-private/PLANNING.md').write_text('WRONG_LEGACY_PLAN')
        (self.root/'CLAUDE.md').write_text('WRONG_LEGACY_CONTEXT')
        prompt=self.root/'.ai-private/prompts/FEATURE.md'
        prompt.write_text(prompt.read_text()+'\nCUSTOM_FEATURE_PROMPT\n')
        (self.root/'frontend/.env').write_text('SECRET_ENV_CONTENT')
        self.invoke('codex','feature','frontend','Implementar REQ-001')
        captured=self.calls()[-1]['prompt']
        for expected in ['PLAN APROBADO CORRECTO','CUSTOM_FEATURE_PROMPT','SOURCE_FRONTEND','CONTRACT_SPECIFICATION']:
            self.assertIn(expected,captured)
        for forbidden in ['WRONG_LEGACY_PLAN','WRONG_LEGACY_CONTEXT','SOURCE_BACKEND','SECRET_ENV_CONTENT']:
            self.assertNotIn(forbidden,captured)
        self.assertTrue((self.root/'frontend/implemented.txt').is_file())
        self.assertEqual(self.data()['execution']['frontend']['status'],'implementing')
        self.assertIsNone(self.data()['execution']['frontend']['approval'])

    def test_changed_approved_plan_blocks_before_provider(self):
        self.approve_specification()
        self.approve_plan()
        (self.root/'.ai-private/planning/frontend/PLAN.md').write_text('Plan modificado después de aprobar.')
        self.invoke('codex','feature','frontend','Implementar',success=False)
        self.assertEqual(self.calls(),[])

    def test_lint_types_playwright_and_fixes_use_the_same_plan_guard(self):
        self.approve_specification()
        self.approve_plan()
        for task in ['lint','types','playwright-test','fix','debug','refactor']:
            with self.subTest(task=task):
                self.invoke('codex',task,'frontend','REQ-001')
                self.assertEqual(self.data()['execution']['frontend']['status'],'implementing')
        self.assertEqual(len(self.calls()),6)

    def test_testing_and_review_produce_evidence_but_never_approve_implementation(self):
        self.approve_specification()
        self.approve_plan()
        self.invoke('codex','test','frontend','Verificar REQ-001')
        state=self.data()['execution']['frontend']
        self.assertEqual(state['status'],'in_review')
        self.assertIn('Evidencia del mock',(self.root/state['evidenceFile']).read_text())
        self.invoke('codex','review','frontend','Revisar REQ-001')
        self.assertEqual(self.data()['execution']['frontend']['status'],'in_review')
        self.assertIsNone(self.data()['execution']['frontend']['approval'])
        self.assertEqual(len(list((self.root/'.ai-private/reviews/frontend').glob('*.md'))),1)
        self.assertIn('Evidencia del mock',self.calls()[-1]['prompt'])

    def test_test_reports_and_caches_are_not_treated_as_source_changes(self):
        self.approve_specification()
        self.approve_plan()
        self.invoke('codex','test','frontend','Verificar',mode='test-artifacts')
        self.assertEqual(self.data()['execution']['frontend']['status'],'in_review')
        self.assertTrue((self.root/'frontend/test-results/result.json').is_file())

    def test_failed_checks_request_changes_and_feature_can_resume(self):
        self.approve_specification()
        self.approve_plan()
        self.invoke('codex','testing','frontend','Verificar',mode='changes')
        self.assertEqual(self.data()['execution']['frontend']['status'],'changes_requested')
        self.invoke('codex','fix','frontend','Corregir')
        self.assertEqual(self.data()['execution']['frontend']['status'],'implementing')
        self.assertIn('Evidencia del mock',self.calls()[-1]['prompt'])

    def test_review_findings_are_loaded_when_fixing_requested_changes(self):
        self.approve_specification()
        self.approve_plan()
        self.invoke('codex','test','frontend','Verificar')
        self.invoke('codex','audit','frontend','Revisar',mode='changes')
        self.assertEqual(self.data()['execution']['frontend']['status'],'changes_requested')
        self.invoke('codex','fix','frontend','Corregir hallazgos')
        self.assertIn('Hallazgos y evidencia sintéticos',self.calls()[-1]['prompt'])

    def test_provider_failure_records_failed_state_session_and_metrics(self):
        self.approve_specification()
        self.invoke('codex','planning','frontend','Preparar',success=False,mode='exit')
        self.assertEqual(self.data()['execution']['frontend']['status'],'failed')
        session=json.loads(next((self.root/'.ai-private/sessions').glob('*.json')).read_text())
        self.assertEqual(session['status'],'failed')
        self.assertEqual(session['exitCode'],7)
        metrics=json.loads(next((self.root/'.ai-private/metrics').glob('*.json')).read_text())
        self.assertIsNone(metrics['tokens'])
        self.assertIsNone(metrics['cost'])
        self.assertGreaterEqual(metrics['durationSeconds'],0)

    def test_zero_exit_without_required_artifacts_does_not_advance(self):
        self.approve_specification()
        self.invoke('codex','planning','frontend','Preparar',success=False,mode='no-result')
        self.assertEqual(self.data()['execution']['frontend']['status'],'failed')
        self.assertIsNone(self.data()['execution']['frontend']['planApproval'])

    def test_provider_cannot_silently_change_an_approved_contract(self):
        self.approve_specification()
        result=self.invoke('codex','planning','frontend','Preparar',success=False,mode='change-contract')
        self.assertIn('Cambió un contrato o control',result.stderr)
        self.assertNotEqual(self.data()['execution']['frontend']['status'],'plan_review')

    def test_auto_provider_configuration_and_explicit_override(self):
        self.approve_specification()
        self.provider_config({'default':'codex','tasks':{'planning':'claude'}})
        self.invoke('planning','frontend','Usar proveedor configurado')
        self.assertEqual(self.calls()[-1]['provider'],'claude')
        self.control('state','frontend','planning','--execution')
        self.invoke('copilot','planning','frontend','Usar proveedor explícito')
        self.assertEqual(self.calls()[-1]['provider'],'copilot')

    def test_fallback_only_before_launch_never_after_provider_failure(self):
        self.approve_specification()
        self.provider_config({'default':'codex','fallbacks':{'planning':['claude']},
                              'adapters':{'codex':['odiseo-missing-provider-executable']}})
        self.invoke('auto','planning','frontend','Preparar')
        self.assertEqual(self.calls()[-1]['provider'],'claude')
        self.control('state','frontend','planning','--execution')
        self.provider_config({'default':'codex','fallbacks':{'planning':['claude']}})
        self.invoke('auto','planning','frontend','Preparar',mode='exit',success=False)
        self.assertEqual([item['provider'] for item in self.calls()],['claude','codex'])

    def test_context_limits_or_missing_prompt_fail_before_launch_and_state_changes(self):
        self.approve_specification()
        before=(self.root/'odiseo.settings.json').read_bytes()
        path=self.root/'.ai-private/config/context.json'
        config=json.loads(path.read_text())
        config['maxChars']=10
        path.write_text(json.dumps(config))
        self.invoke('codex','planning','frontend','Preparar',success=False)
        self.assertEqual(self.calls(),[])
        self.assertEqual(before,(self.root/'odiseo.settings.json').read_bytes())

    def test_nested_directory_and_explicit_project_root(self):
        self.approve_specification()
        self.invoke('codex','planning','frontend','Preparar',cwd=self.root/'frontend')
        self.control('state','frontend','planning','--execution')
        self.environment['ODISEO_PROJECT_ROOT']=str(self.root)
        self.invoke('codex','planning','frontend','Preparar desde fuera',cwd=self.temp.name)
        self.assertEqual(len(self.calls()),2)

    def test_consultation_modes_do_not_change_workflow_or_publish(self):
        before=(self.root/'odiseo.settings.json').read_bytes()
        for task in ['chat','explain','commit','pr']:
            self.invoke('codex',task,'Explicar el alcance')
        self.assertEqual(before,(self.root/'odiseo.settings.json').read_bytes())
        self.assertEqual(len(self.calls()),4)
        self.assertIn('no ejecutan commits ni publican PRs',self.calls()[-1]['prompt'])

    def test_custom_plan_path_from_settings_is_used_by_planning_and_feature(self):
        self.approve_specification()
        data=self.data()
        custom='.ai-private/planning/frontend/ticket-01234.md'
        data['execution']['frontend']['planFile']=custom
        (self.root/'odiseo.settings.json').write_text(json.dumps(data))
        self.invoke('codex','planning','frontend','Preparar ticket 01234')
        self.assertEqual(Path(self.calls()[-1]['paths']['plan']).resolve(),(self.root/custom).resolve())
        self.assertIn('PLAN DEL MOCK',(self.root/custom).read_text())
        self.assertEqual(Path(self.calls()[-1]['paths']['html']).resolve(),(self.root/custom).with_suffix('.html').resolve())
        self.assertTrue((self.root/custom).with_suffix('.html').is_file())
        self.control('approve-plan','frontend','--execution','--by','Responsable de prueba')
        self.invoke('codex','feature','frontend','Implementar ticket 01234')
        self.assertIn(custom,self.calls()[-1]['prompt'])
        self.assertIn('ODISEO:PENDING',(self.root/'.ai-private/planning/frontend/PLAN.md').read_text())

    def test_readonly_consultation_detects_source_changes(self):
        before=(self.root/'odiseo.settings.json').read_bytes()
        self.invoke('codex','explain','Explicar el proyecto',mode='change-code',success=False)
        self.assertEqual(before,(self.root/'odiseo.settings.json').read_bytes())
        session=json.loads(next((self.root/'.ai-private/sessions').glob('*.json')).read_text())
        self.assertEqual(session['status'],'failed')

    def test_secret_files_are_excluded_even_from_tracked_diffs_and_explicit_context(self):
        self.approve_specification()
        self.approve_plan()
        prefix=['git','-C',str(self.root),'-c','core.hooksPath=/dev/null','-c','commit.gpgsign=false',
                '-c','user.name=Runtime Test','-c','user.email=runtime@example.invalid']
        subprocess.run(prefix+['init','-q'],check=True,capture_output=True)
        secret=self.root/'frontend/.env'
        secret.write_text('NEVER_INCLUDE_THIS_SECRET=first')
        subprocess.run(prefix+['add','-f','frontend/.env','frontend/app.js'],check=True,capture_output=True)
        subprocess.run(prefix+['commit','-q','-m','fixture'],check=True,capture_output=True)
        secret.write_text('NEVER_INCLUDE_THIS_SECRET=second')
        app=self.root/'frontend/app.js'
        app.write_text(app.read_text()+'\n// visible diff\n')
        path=self.root/'.ai-private/config/context.json'
        config=json.loads(path.read_text())
        config['feature']['include'].append('git-diff')
        config['feature']['files']=['frontend/.env']
        path.write_text(json.dumps(config))
        self.invoke('codex','feature','frontend','REQ-001')
        self.assertNotIn('NEVER_INCLUDE_THIS_SECRET',self.calls()[-1]['prompt'])
        self.assertIn('visible diff',self.calls()[-1]['prompt'])

    def test_missing_prompt_blocks_without_silent_context_fallback(self):
        self.approve_specification()
        before=(self.root/'odiseo.settings.json').read_bytes()
        (self.root/'.ai-private/prompts/PLANNING.md').unlink()
        (self.root/'templates/ai-private/prompts/PLANNING.md').unlink()
        self.invoke('codex','planning','frontend','Preparar',success=False)
        self.assertEqual(before,(self.root/'odiseo.settings.json').read_bytes())
        self.assertEqual(self.calls(),[])

    def test_planning_requires_the_requested_html_before_review(self):
        self.approve_specification()
        self.invoke('codex','planning','frontend','Preparar navegable',mode='no-html',success=False)
        self.assertEqual(self.data()['execution']['frontend']['status'],'failed')
        self.assertIsNone(self.data()['execution']['frontend']['planApproval'])

    def test_existing_stale_html_does_not_satisfy_a_new_planning(self):
        self.approve_specification()
        html=self.root/'.ai-private/planning/frontend/PLAN.html'
        html.write_text('<html><body>Plan anterior</body></html>')
        self.invoke('codex','planning','frontend','Preparar navegable',mode='no-html',success=False)
        self.assertEqual(self.data()['execution']['frontend']['status'],'failed')

    def test_invalid_html_does_not_advance_to_review(self):
        self.approve_specification()
        self.invoke('codex','planning','frontend','Preparar navegable',mode='invalid-html',success=False)
        self.assertEqual(self.data()['execution']['frontend']['status'],'failed')

    def test_planning_html_can_be_disabled_explicitly(self):
        self.approve_specification()
        self.invoke('codex','--planning','false','planning','frontend','Solo Markdown')
        self.assertIsNone(self.calls()[-1]['paths']['html'])
        self.assertFalse((self.root/'.ai-private/planning/frontend/PLAN.html').exists())
        self.assertEqual(self.data()['execution']['frontend']['status'],'plan_review')

    def test_feature_html_remains_opt_in(self):
        self.approve_specification()
        self.approve_plan()
        self.invoke('codex','feature','frontend','REQ-001')
        self.assertIsNone(self.calls()[-1]['paths']['html'])
        self.invoke('--planning','true','codex','feature','frontend','REQ-001 con HTML')
        html=Path(self.calls()[-1]['paths']['html'])
        self.assertTrue(html.is_file())
        self.assertEqual(html.parent,self.root.resolve()/'.ai-private/reports/frontend')

    def test_user_text_is_passed_as_data_without_shell_evaluation(self):
        self.approve_specification()
        marker=Path(self.temp.name)/'must-not-exist'
        request='Ticket; $(touch '+str(marker)+') `echo example`'
        self.invoke('codex','planning','frontend',request)
        self.assertFalse(marker.exists())
        self.assertIn(request,self.calls()[-1]['prompt'])


if __name__=='__main__':
    unittest.main()
