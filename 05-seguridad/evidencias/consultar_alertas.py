"""Muestra las alertas de seguridad abiertas del repositorio (CodeQL y Dependabot)."""
import json
import subprocess

GH = r"C:\Program Files\GitHub CLI\gh.exe"
REPO = "garinostroza-lab/AUY1102-Pipeline"


def consultar(ruta):
    salida = subprocess.run([GH, "api", ruta], capture_output=True, text=True)
    if salida.returncode != 0:
        return []
    try:
        return json.loads(salida.stdout)
    except json.JSONDecodeError:
        return []


print(f"Repositorio: {REPO}\n")
print("CodeQL (code scanning)")
print("-" * 62)
alertas = consultar(f"repos/{REPO}/code-scanning/alerts?state=open")
if not alertas:
    print("  sin alertas abiertas")
for a in alertas:
    ubi = a["most_recent_instance"]["location"]
    print(f"  {a['rule']['id']:<28} {ubi['path']}:{ubi['start_line']}")

print("\nDependabot")
print("-" * 62)
deps = consultar(f"repos/{REPO}/dependabot/alerts?state=open")
if not deps:
    print("  sin alertas abiertas")
for d in deps[:6]:
    print(f"  {d['dependency']['package']['name']:<18} {d['security_advisory']['severity']:<8} {d['state']}")
if len(deps) > 6:
    print(f"  ... y {len(deps) - 6} mas")

print(f"\nTotal: {len(alertas)} de CodeQL, {len(deps)} de Dependabot")
