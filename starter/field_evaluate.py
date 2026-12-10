#!/usr/bin/env python3
"""Deterministic checks and persistence for F.I.E.L.D. evaluation packets."""
import argparse, hashlib, json, re, sys
from datetime import datetime, timezone
from pathlib import Path

HERE=Path(__file__).resolve().parent
ASSET_ROOT=HERE / "core_pack" if (HERE / "core_pack").is_dir() else HERE.parent
STATUSES={"Draft","Evidence-backed","Proposed","Unresolved","Owner-validated","Approved"}
LABELS={"id":("ID","Identificador"),"language":("Language","Idioma"),"status":("Status","Estado"),
"owner":("Owner","Responsable"),"created_at":("Created at","Fecha de creación"),
"sources":("Sources / evidence","Fuentes / evidencia"),"assumptions":("Assumptions","Supuestos"),
"open_questions":("Open questions","Preguntas abiertas"),"version":("Version","Versión")}
PLACEHOLDER=re.compile(r"\[[^\]]*\]|\b(?:TBD|TODO|Unresolved|Sin resolver)\b",re.I)

def read_json(path):
    try:return json.loads(Path(path).read_text(encoding="utf-8"))
    except FileNotFoundError as exc:raise ValueError(f"File not found / Archivo no encontrado: {path}") from exc
    except json.JSONDecodeError as exc:raise ValueError(f"Invalid JSON / JSON inválido: {path}:{exc.lineno}") from exc

def extract_fields(text):
    values={}
    for key,names in LABELS.items():
        for name in names:
            m=re.search(r"^\s*(?:[-*]\s*)?(?:\*\*)?"+re.escape(name)+r"(?:\*\*)?\s*:\s*(.*?)\s*$",text,re.I|re.M)
            if m:values[key]=m.group(1).strip();break
    return values

def add(findings,cid,result,message,ref,evidence=None):
    findings.append({"criterion_id":cid,"result":result,"finding":message,"requirement_ref":ref,"evidence_refs":evidence or []})

def evaluate(packet_path,workspace,previous=None):
    packet=read_json(packet_path); root=Path(workspace).expanduser().resolve()
    if not isinstance(packet,dict):raise ValueError("Packet must be a JSON object / El paquete debe ser objeto JSON.")
    manifest=read_json(root/".field/manifest.json")
    contracts=read_json(ASSET_ROOT/"contracts/artifacts.json"); stages=read_json(ASSET_ROOT/"contracts/stages.json")
    registry=read_json(ASSET_ROOT/"contracts/evaluation-criteria.json")
    locale=packet.get("locale")
    if locale not in ("en","es") or locale!=manifest.get("locale"):raise ValueError("Packet locale must match workspace locale / El idioma debe coincidir con el workspace.")
    artifact=packet.get("artifact") if isinstance(packet.get("artifact"),dict) else {}
    aid,version,path=artifact.get("id"),artifact.get("version"),artifact.get("path")
    registered={x.get("id"):x for x in contracts.get("artifacts",[]) if isinstance(x,dict)}
    if aid not in registered:raise ValueError(f"Unknown artifact ID / ID de artefacto desconocido: {aid!r}")
    if not isinstance(version,str) or not version.strip() or not isinstance(path,str) or not path.strip():raise ValueError("Artifact ID, path, and version are required / Se requieren ID, ruta y versión.")
    artifact_file=(root/path).resolve()
    try:artifact_file.relative_to(root)
    except ValueError as exc:raise ValueError("Artifact path must stay within workspace / La ruta debe permanecer dentro del workspace.") from exc
    text=artifact_file.read_text(encoding="utf-8")
    vals=extract_fields(text); findings=[]
    for field in contracts.get("required_metadata",[]):
        value=vals.get(field); ref=f"contracts/artifacts.json#/required_metadata/{field}"
        if not value:add(findings,f"metadata-{field}","fail",f"Required metadata {field!r} is missing.",ref)
        elif field=="status" and value not in STATUSES:add(findings,f"metadata-{field}","fail",f"Status {value!r} is not a single allowed status.",ref)
        elif field=="language" and value.lower()!=locale:add(findings,f"metadata-{field}","fail",f"Artifact locale {value!r} differs from {locale!r}.",ref)
        elif not value.strip() or PLACEHOLDER.search(value) or value in {"-","—","None","Ninguno"}:add(findings,f"metadata-{field}","unknown",f"Metadata {field!r} is unresolved or a placeholder.",ref)
        else:add(findings,f"metadata-{field}","pass",f"Metadata {field!r} is recorded.",ref)
    if vals.get("id") and vals["id"]!=aid:add(findings,"artifact-id-match","fail","Document ID differs from packet ID.","contracts/artifacts.json#/artifacts")
    else:add(findings,"artifact-id-match","pass","Document ID matches registered ID.","contracts/artifacts.json#/artifacts")
    stage=registered[aid].get("stage");session=read_json(root/".field/session.json")
    stage_ids={x.get("id") for x in stages.get("stages",[]) if isinstance(x,dict)}
    if stage not in stage_ids:add(findings,"stage-gate-input","fail","Artifact stage is not registered.","contracts/stages.json#/stages")
    elif session.get("stage") and session["stage"]!=stage:add(findings,"stage-gate-input","unknown",f"Artifact is for stage {stage}; session is at {session['stage']}.","contracts/stages.json#/stages")
    else:add(findings,"stage-gate-input","pass",f"Artifact is registered for stage {stage}.","contracts/stages.json#/stages")
    evidence=packet.get("evidence",[])
    eids={e.get("id") for e in evidence if isinstance(e,dict) and isinstance(e.get("id"),str) and isinstance(e.get("source"),str) and e["source"].strip() and isinstance(e.get("claim"),str) and e["claim"].strip()}
    criteria={x["id"]:x for x in registry.get("criteria",[])}; seen={"source-traceability"}
    source_text=vals.get("sources","")
    listed_refs=re.findall(r"\b[A-Za-z][A-Za-z0-9]*-\d+\b",source_text)
    if not listed_refs:
        add(findings,"source-traceability","unknown","No stable evidence IDs were found in the artifact source field.",criteria["source-traceability"]["requirement_ref"])
    elif any(ref not in eids for ref in listed_refs):
        add(findings,"source-traceability","fail","One or more source IDs in the artifact are absent from the packet evidence list.",criteria["source-traceability"]["requirement_ref"],[ref for ref in listed_refs if ref in eids])
    else:
        add(findings,"source-traceability","pass","Artifact source IDs resolve to packet evidence entries.",criteria["source-traceability"]["requirement_ref"],listed_refs)
    for item in packet.get("findings",[]):
        if not isinstance(item,dict):continue
        cid=item.get("criterion_id")
        if cid=="source-traceability":continue  # computed above from the artifact; the deterministic check wins
        if cid not in criteria:raise ValueError(f"Unknown criterion / Criterio desconocido: {cid!r}")
        if cid in seen:raise ValueError(f"Duplicate criterion / Criterio duplicado: {cid!r}")
        seen.add(cid); c=criteria[cid]; result=item.get("result")
        refs=item.get("evidence_refs",[])
        if result not in {"pass","fail","unknown"}:result="unknown"
        if not isinstance(refs,list) or any(r not in eids for r in refs):refs=[];result="unknown"
        if result!="unknown" and not refs:result="unknown"
        if item.get("requirement_ref")!=c["requirement_ref"]:result="unknown"
        message=item.get("finding")
        if not isinstance(message,str) or not message.strip():message="No finding supplied.";result="unknown"
        add(findings,cid,result,message,c["requirement_ref"],refs)
    for cid,c in criteria.items():
        if cid not in seen:add(findings,cid,"unknown","No finding supplied; criterion remains unresolved.",c["requirement_ref"])
    ranks={"Continue":0,"Revise":1,"Pause":2,"Stop":3}; recommendation="Continue"
    for f in findings:
        c=criteria.get(f["criterion_id"],{})
        if f["result"]=="fail":candidate={"revise":"Revise","pause":"Pause","stop":"Stop"}.get(c.get("failure_action"),"Revise")
        elif f["result"]=="unknown":candidate="Pause" if c.get("severity")=="critical" else "Revise"
        else:candidate="Continue"
        if ranks[candidate]>ranks[recommendation]:recommendation=candidate
    cycle=packet.get("revision_cycle",1)
    if not isinstance(cycle,int) or cycle<1:raise ValueError("revision_cycle must be positive / revision_cycle debe ser positivo.")
    previous_path=None
    if previous:
        previous_path=Path(previous).expanduser();previous_path=previous_path if previous_path.is_absolute() else root/previous_path
        if not previous_path.is_file():raise ValueError(f"Previous evaluation not found / Evaluación anterior no encontrada: {previous_path}")
        cycle=max(cycle,int(read_json(previous_path).get("revision_cycle",0))+1)
    if cycle>int(registry.get("maximum_revision_cycles",3)) and recommendation in {"Revise","Pause"}:recommendation="Pause"
    evaluator=packet.get("evaluator") if isinstance(packet.get("evaluator"),dict) else {}
    record={"schema_version":"0.1","criteria_version":registry["criteria_version"],
      "created_at":datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00","Z"),
      "locale":locale,"evaluator":{"mode":evaluator.get("mode","deterministic"),"name":evaluator.get("name","F.I.E.L.D. deterministic evaluator"),"runtime":evaluator.get("runtime","none")},
      "decision_owner":packet.get("decision_owner") or "Unresolved","artifact":{"id":aid,"version":version,"path":path,"sha256":hashlib.sha256(text.encode()).hexdigest()},
      "revision_cycle":cycle,"findings":findings,"recommendation":recommendation,
      "confidence":"Limited to structural checks and supplied evidence references.",
      "limitations":["Source truth and semantic sufficiency are not verified.","The evaluator cannot approve artifacts or replace a human decision owner."],
      "approval_status":"Not approved by evaluator","previous_evaluation":str(previous_path) if previous_path else None}
    dest=root/".field/evaluations";dest.mkdir(parents=True,exist_ok=True)
    safe_id=re.sub(r"[^a-z0-9-]+","-",aid.lower()).strip("-");safe_v=re.sub(r"[^a-zA-Z0-9.-]+","-",version)
    output=dest/f"{safe_id}-v{safe_v}-cycle-{cycle}.json"
    try:
        with output.open("x",encoding="utf-8") as stream:json.dump(record,stream,ensure_ascii=False,indent=2);stream.write("\n")
    except FileExistsError as exc:raise ValueError(f"Refusing to overwrite / No se sobrescribe: {output}") from exc
    return record,output

def main(argv=None):
    p=argparse.ArgumentParser(description="Evaluate F.I.E.L.D. evidence without approving work / Evaluar evidencia sin aprobar el trabajo.")
    p.add_argument("packet");p.add_argument("--workspace",default=".");p.add_argument("--previous")
    a=p.parse_args(argv)
    try:r,path=evaluate(a.packet,a.workspace,a.previous)
    except (OSError,ValueError) as exc:print(f"F.I.E.L.D. evaluation: {exc}",file=sys.stderr);return 2
    print(f"Recommendation / Recomendación: {r['recommendation']}\nRecord / Registro: {path}")
    return 0
if __name__=="__main__":raise SystemExit(main())
