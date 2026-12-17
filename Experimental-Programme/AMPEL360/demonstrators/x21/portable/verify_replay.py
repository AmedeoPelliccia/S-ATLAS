from pathlib import Path
import hashlib, json, zipfile, subprocess, sys
from tempfile import TemporaryDirectory
from importlib.metadata import version
def sha(data):
    return hashlib.sha256(data).hexdigest()
def load(path):
    return json.loads(path.read_text('utf-8-sig'))
def run(nha):
    work=Path(__file__).parent
    script=work/'replay_x21.py'
    archive=work/'S-ATLAS_X21_NHA_replay.zip'
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
        files={name:z.read(name) for name in z.namelist()}
        assert len(files)==len(z.namelist())==20
    manifest={line.split('  ')[1]:line.split('  ')[0] for line in files['SHA256.txt'].decode().splitlines()}
    assert manifest=={f:sha(b) for f,b in files.items() if f!='SHA256.txt'}
    xml={f:sha(b) for f,b in files.items() if f.endswith('.XML')}
    current=sum(f.startswith('current/') for f in xml)
    assert len(xml)==10 and current==7
    folder=nha/'output/csdb'
    canonical={f.relative_to(folder).as_posix():sha(f.read_bytes()) for f in folder.rglob('*.XML')}
    assert canonical==xml
    assert xml=={d['file']:d['sha256'] for d in load(nha/'checks/issue6.json')['documents']}
    assert xml==load(nha/'checks/applicability.json')['sha256']
    bindings={f:sha(b) for f,b in files.items() if f.startswith('sources/')}
    assert len(bindings)==6
    lock=load(nha/'input_lock.json')
    for f,h in bindings.items():
        assert h==sha((nha/f).read_bytes())==lock[f]
    assert files['load_path.schema.json']==(nha/'load_path.schema.json').read_bytes()
    msg=next(c['properties']['payload'] for c in load(nha/'exchange.schema.json')['oneOf']
             if c['properties']['kind']['const']=='DRAFT_REQUEST')
    assert json.loads(files['load_path_payload.schema.json'])==msg['properties']['load_path']
    entries=load(nha/'output/load_path_trace.json')['records']
    expected=[dict(series=r['series'],msns=r['msns'],decision=r['decision'],
             dm=Path(r['current_dm']['ref']).name,sha256=r['current_dm']['sha256']) for r in entries]
    assert json.loads(files['load_path_trace.json'])==expected
    with TemporaryDirectory(dir=work) as td:
        zpath=Path(td)/archive.name
        subprocess.run([sys.executable,'-B',str(script.resolve())],cwd=td,check=True)
        with zipfile.ZipFile(zpath) as second:
            assert files=={name:second.read(name) for name in second.namelist()}
        before=zpath.read_bytes()
        duplicate=subprocess.run([sys.executable,'-B',str(script.resolve())],cwd=td,capture_output=True)
        assert duplicate.returncode and b'FileExistsError' in duplicate.stderr and zpath.read_bytes()==before
    return dict(result='PASS',scope='X21/0.2.0 portable XML replay. Evidence comparison with the saved XSD and applicability reports. No new validation of the engineering assumptions.',
                python=sys.version.split()[0],jsonschema=version('jsonschema'),script=script.name,script_sha256=sha(script.read_bytes()),
                archive=archive.name,archive_sha256=sha(archive.read_bytes()),member_count=len(files),
                current_xml=current,historical_xml=len(xml)-current,
                authoritative_records_verified=len(bindings),load_path_schemas_verified=2,traceable_decisions=len(expected),
                manifest_verified=len(manifest),second_build_identical_members=True,refuses_overwrite=True,
                xml_sha256=xml,source_sha256=bindings)
if __name__=='__main__':
    r=run(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[2]/'NHA')
    print(json.dumps(r,indent=2))
    Path(__file__).with_name('replay_verification.json').write_bytes((json.dumps(r,sort_keys=True,indent=2)+'\n').encode())

