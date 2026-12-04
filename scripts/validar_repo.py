#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Validador de integridad del repositorio (solo lectura, Python 3.7+).

Uso: python -I -B scripts/validar_repo.py [--estricto] [--json]
"""

import argparse
import json
import os
import re
import sys
import tokenize
from pathlib import Path
from urllib.parse import unquote

sys.dont_write_bytecode = True

RAIZ = Path(__file__).resolve().parents[1]
PROPIO = Path(__file__).resolve()

# "projects" y las subcarpetas de "piezas" solo se ignoran en la raíz; el resto,
# a cualquier profundidad.
IGNORAR_MD = {".git", ".venv", "node_modules", ".work"}
IGNORAR_PY = {".git", ".venv", "node_modules", ".work"}
IGNORAR_HIGIENE = {".git", ".venv", "node_modules"}

CERCA = re.compile(r"^\s*(?:>\s*)*(`{3,}|~{3,})(.*)$")
CODIGO_EN_LINEA = re.compile(r"(`+)(?:(?!\1).)+?\1")
ENLACE = re.compile(
    r"\]\(\s*(<[^<>]*>|(?:[^()\s]|\((?:[^()\s])*\))+)"
    r"(?:\s+(?:\"[^\"]*\"|'[^']*'|\([^()]*\)))?\s*\)"
)
DEFINICION = re.compile(r"^ {0,3}\[(?!\^)[^\]]+\]:\s*(<[^<>]*>|\S+)")
ESQUEMA = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]+:")
# Trozo con forma de ruta o URL: corta en espacios, comillas y puntuación Markdown.
RUTA = re.compile(r"[^\s`'\"()\[\]<>{}|,;=*]+")


class Check:
    def __init__(self, numero, titulo):
        self.numero = numero
        self.titulo = titulo
        self.fallos = []
        self.avisos = []
        self.revisados = {}

    @property
    def estado(self):
        if self.fallos:
            return "FALLO"
        return "AVISO" if self.avisos else "OK"

    def contar(self, clave, cantidad=1):
        self.revisados[clave] = self.revisados.get(clave, 0) + cantidad

    def como_dict(self):
        return {
            "numero": self.numero,
            "titulo": self.titulo,
            "estado": self.estado,
            "revisados": self.revisados,
            "fallos": self.fallos,
            "avisos": self.avisos,
        }


def relativa(ruta):
    try:
        return ruta.relative_to(RAIZ).as_posix()
    except ValueError:
        return str(ruta)


def recorrer(ignorar):
    """Devuelve (carpeta, subcarpetas, archivos) sin entrar en lo ignorado."""
    for base, carpetas, archivos in os.walk(str(RAIZ)):
        carpeta = Path(base)
        carpetas[:] = sorted(
            c for c in carpetas
            if c not in ignorar and not (carpeta == RAIZ and c == "projects")
        )
        # Las piezas locales son privadas (git las ignora); piezas/README.md sí se revisa.
        if carpeta == RAIZ / "piezas":
            carpetas[:] = []
        yield carpeta, carpetas, sorted(archivos)


def archivos_con(extensiones, ignorar):
    for carpeta, _, archivos in recorrer(ignorar):
        for nombre in archivos:
            if Path(nombre).suffix.lower() in extensiones:
                yield carpeta / nombre


def leer(ruta, check):
    try:
        return ruta.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as error:
        check.fallos.append("%s -> no se pudo leer como UTF-8: %s" % (relativa(ruta), error))
        return None


def lineas_sin_cercas(texto):
    """(número, línea) de todo lo que está fuera de bloques de código cercados."""
    abierta = None
    for numero, linea in enumerate(texto.split("\n"), 1):
        marca = CERCA.match(linea)
        if abierta:
            if (marca and marca.group(1)[0] == abierta[0]
                    and len(marca.group(1)) >= len(abierta)
                    and not marca.group(2).strip()):
                abierta = None
            continue
        # Una cerca de acentos graves no admite acentos graves en su etiqueta.
        if marca and not (marca.group(1)[0] == "`" and "`" in marca.group(2)):
            abierta = marca.group(1)
            continue
        yield numero, linea


# --- Check 1 ---------------------------------------------------------------

def check_enlaces(check):
    for md in archivos_con({".md"}, IGNORAR_MD):
        texto = leer(md, check)
        if texto is None:
            continue
        check.contar("archivos_md")
        for numero, linea in lineas_sin_cercas(texto):
            limpia = CODIGO_EN_LINEA.sub("``", linea)
            destinos = ENLACE.findall(limpia)
            definicion = DEFINICION.match(limpia)
            if definicion:
                destinos.append(definicion.group(1))
            for destino in destinos:
                destino = destino.strip("<>").strip()
                if (not destino or destino.startswith("#") or destino.startswith("//")
                        or ESQUEMA.match(destino)):
                    continue
                ruta = unquote(destino.split("#", 1)[0].split("?", 1)[0])
                if not ruta:
                    continue
                check.contar("enlaces")
                # Un "/" inicial se interpreta desde la raíz del repositorio.
                base = RAIZ if ruta.startswith("/") else md.parent
                if not (base / ruta.lstrip("/")).exists():
                    check.fallos.append("%s:%d -> %s" % (relativa(md), numero, destino))


# --- Check 2 ---------------------------------------------------------------

def ruta_obsoleta(trozo, archivo, skills):
    ruta = trozo.replace("\\", "/").rstrip(".:!?")
    if "://" in ruta or ruta.startswith("github.com/"):
        return False
    resto = ruta
    while resto.startswith("./") or resto.startswith("../"):
        resto = resto.split("/", 1)[1]
    partes = resto.split("/")
    if len(partes) < 2:
        return False
    vieja = partes[0] == "content-creator" or (
        partes[0] == "skills" and partes[1] in skills)
    if not vieja:
        return False
    # Un "../skills/x" escrito dentro de .claude/ es válido si resuelve ahí.
    if ruta.startswith("../"):
        destino = (archivo.parent / ruta.split("#", 1)[0]).resolve()
        if destino.exists():
            return False
    return True


def check_obsoletas(check):
    skills = {p.parent.name for p in RAIZ.glob(".claude/skills/*/SKILL.md")}
    for archivo in archivos_con({".md", ".py"}, IGNORAR_PY):
        if archivo.resolve() == PROPIO:
            continue
        texto = leer(archivo, check)
        if texto is None:
            continue
        check.contar("archivos")
        for numero, linea in enumerate(texto.split("\n"), 1):
            for trozo in RUTA.findall(linea):
                if ruta_obsoleta(trozo, archivo, skills):
                    check.fallos.append("%s:%d -> %s" % (relativa(archivo), numero, trozo))


# --- Check 3 ---------------------------------------------------------------

def valor_yaml(crudo, donde, check):
    """Valida un escalar en una línea y lo devuelve sin comillas."""
    valor = crudo.strip()
    if not valor:
        return ""
    if valor[0] in "\"'":
        patron = (r'^"((?:[^"\\]|\\.)*)"(?:\s+#.*)?$' if valor[0] == '"'
                  else r"^'((?:[^']|'')*)'(?:\s+#.*)?$")
        partes = re.match(patron, valor)
        if not partes:
            check.fallos.append("%s -> comillas sin cerrar o texto tras ellas" % donde)
            return valor
        return partes.group(1)
    if ": " in valor or " #" in valor or valor.endswith(":"):
        check.fallos.append("%s -> valor sin comillas con ': ' o ' #' (ponlo entre comillas)" % donde)
    elif valor[0] in "@`%":
        check.fallos.append("%s -> valor sin comillas que empieza por '%s'" % (donde, valor[0]))
    return valor


def lista_en_linea(valor, donde, check):
    valor = valor.strip()
    if valor.startswith("["):
        if not valor.endswith("]"):
            check.fallos.append("%s -> lista '[' sin cerrar" % donde)
        valor = valor.strip("[]")
        return [valor_yaml(v, donde, check) for v in valor.split(",") if v.strip()]
    valor = valor_yaml(valor, donde, check)
    return [v.strip() for v in valor.split(",") if v.strip()]


def leer_frontmatter(ruta, check):
    """Devuelve {clave: texto o lista}, o None si no hay frontmatter utilizable."""
    nombre = relativa(ruta)
    try:
        datos = ruta.read_bytes()
        if datos.startswith(b"\xef\xbb\xbf"):
            check.fallos.append("%s:1 -> tiene BOM UTF-8" % nombre)
        lineas = datos.decode("utf-8-sig").splitlines()
    except (OSError, UnicodeError) as error:
        check.fallos.append("%s -> no se pudo leer como UTF-8: %s" % (nombre, error))
        return None
    if not lineas or lineas[0].rstrip() != "---":
        check.fallos.append("%s:1 -> falta el '---' de apertura" % nombre)
        return None
    for fin in range(1, len(lineas)):
        if lineas[fin].rstrip() == "---":
            break
    else:
        check.fallos.append("%s -> falta el '---' de cierre" % nombre)
        return None

    campos = {}
    clave = None
    bloque = False  # dentro de un escalar de bloque (| o >)
    for indice in range(1, fin):
        linea = lineas[indice]
        donde = "%s:%d" % (nombre, indice + 1)
        texto = linea.strip()
        sangrada = linea[:1] in (" ", "\t")
        if not texto:
            continue
        if bloque and sangrada:
            campos[clave] = (campos[clave] + " " + texto).strip()
            continue
        if texto.startswith("#"):
            continue
        elemento = re.match(r"^\s*-(?:\s+(.*))?$", linea)
        if elemento and clave and (campos[clave] == "" or isinstance(campos[clave], list)):
            if campos[clave] == "":
                campos[clave] = []
            campos[clave].append(valor_yaml(elemento.group(1) or "", donde, check))
            continue
        if sangrada and clave:
            # Continuación de un valor multilínea o mapa anidado.
            anidado = re.match(r"^[^:\s\"']+:(?:\s+(.*))?$", texto)
            valor_yaml((anidado.group(1) or "") if anidado else texto, donde, check)
            if isinstance(campos[clave], str):
                campos[clave] = (campos[clave] + " " + texto).strip()
            continue
        par = re.match(r"^([A-Za-z0-9_.-]+):(?:\s+(.*))?$", linea.rstrip())
        if not par:
            check.fallos.append("%s -> línea que no es 'clave: valor'" % donde)
            continue
        clave, crudo = par.group(1), (par.group(2) or "").strip()
        if clave in campos:
            check.fallos.append("%s -> clave repetida '%s'" % (donde, clave))
        bloque = bool(re.match(r"^[|>][0-9+-]*(?:\s+#.*)?$", crudo))
        if bloque:
            campos[clave] = ""
        elif crudo.startswith("["):
            campos[clave] = lista_en_linea(crudo, donde, check)
        else:
            campos[clave] = valor_yaml(crudo, donde, check)
    return campos


def check_frontmatter(check):
    skills = sorted(RAIZ.glob(".claude/skills/*/SKILL.md"))
    agentes = sorted(RAIZ.glob(".claude/agents/*.md"))
    elementos = [(p, p.parent.name, False) for p in skills]
    elementos += [(p, p.stem, True) for p in agentes]
    existentes = {p.parent.name for p in skills}
    check.contar("skills", len(skills))
    check.contar("agentes", len(agentes))

    for ruta, esperado, es_agente in elementos:
        campos = leer_frontmatter(ruta, check)
        if campos is None:
            continue
        nombre = relativa(ruta)
        obligatorios = ["name", "description"] + (["tools"] if es_agente else [])
        for campo in obligatorios:
            if not campos.get(campo):
                check.fallos.append("%s -> falta el campo obligatorio '%s'" % (nombre, campo))
        if campos.get("name") and campos["name"] != esperado:
            check.fallos.append("%s -> name '%s' no coincide con '%s'" % (nombre, campos["name"], esperado))
        if es_agente and campos.get("skills"):
            citadas = campos["skills"]
            if isinstance(citadas, str):
                citadas = [s.strip() for s in citadas.split(",") if s.strip()]
            for skill in citadas:
                check.contar("skills_citadas")
                if skill not in existentes:
                    check.fallos.append("%s -> skill inexistente '%s'" % (nombre, skill))


# --- Check 4 ---------------------------------------------------------------

def mencionado(nombre, tipo, texto):
    """Cuenta `nombre`, `/nombre`, /nombre o una ruta; no la palabra suelta en prosa."""
    n = re.escape(nombre)
    patron = r"`/?%s`|(?<![\w./-])/%s(?![\w-])|%s/%s(?![\w-])" % (n, n, tipo, n)
    return re.search(patron, texto) is not None


def agentes_en_tabla(texto):
    """(línea, nombre) de las tablas de agentes bajo el encabezado 'Equipo'."""
    nivel = None
    tabla = []
    tablas = []
    for numero, linea in list(lineas_sin_cercas(texto)) + [(0, "")]:
        titulo = re.match(r"^(#{1,6})\s+(.*)$", linea)
        if titulo:
            if "equipo" in titulo.group(2).lower():
                nivel = len(titulo.group(1))
            elif nivel and len(titulo.group(1)) <= nivel:
                nivel = None
        if nivel and linea.lstrip().startswith("|"):
            celda = linea.strip().strip("|").split("|")[0].strip()
            tabla.append((numero, celda))
        elif tabla:
            tablas.append(tabla)
            tabla = []

    encontrados = []
    hay_tabla = False
    for filas in tablas:
        if not filas[0][1].strip("*` ").lower().startswith("agente"):
            continue
        hay_tabla = True
        for numero, celda in filas[1:]:
            if not celda.strip(":- "):
                continue
            citados = re.findall(r"`([^`]+)`", celda)
            if not citados:
                citados = [re.sub(r"^\[([^\]]*)\]\(.*\)$", r"\1", celda).strip("* ")]
            # "/nombre" es una skill, no un agente.
            encontrados += [(numero, c) for c in citados if not c.startswith("/")]
    return hay_tabla, encontrados


def check_inventario(check):
    readme = RAIZ / "README.md"
    if not readme.is_file():
        check.fallos.append("README.md -> no existe")
        return
    texto = leer(readme, check)
    if texto is None:
        return
    agentes = sorted(p.stem for p in RAIZ.glob(".claude/agents/*.md"))
    skills = sorted(p.parent.name for p in RAIZ.glob(".claude/skills/*/SKILL.md"))
    check.contar("agentes", len(agentes))
    check.contar("skills", len(skills))
    for agente in agentes:
        if not mencionado(agente, "agents", texto):
            check.fallos.append("README.md -> no menciona el agente '%s'" % agente)
    for skill in skills:
        if not mencionado(skill, "skills", texto):
            check.fallos.append("README.md -> no menciona la skill '%s'" % skill)
    hay_tabla, citados = agentes_en_tabla(texto)
    if not hay_tabla:
        check.avisos.append("README.md -> no se encontró la tabla de agentes bajo 'Equipo'")
    for numero, agente in citados:
        check.contar("filas_equipo")
        if agente not in agentes:
            check.fallos.append("README.md:%d -> agente '%s' sin archivo en .claude/agents/" % (numero, agente))


# --- Checks 5 y 6 ----------------------------------------------------------

def check_sintaxis(check):
    for script in archivos_con({".py"}, IGNORAR_PY):
        check.contar("scripts_py")
        try:
            with tokenize.open(str(script)) as archivo:
                fuente = archivo.read()
            compile(fuente, str(script), "exec", dont_inherit=True)
        except SyntaxError as error:
            check.fallos.append("%s:%s -> %s" % (relativa(script), error.lineno or "?", error.msg))
        except (OSError, UnicodeError, ValueError) as error:
            check.fallos.append("%s -> %s" % (relativa(script), error))


def check_higiene(check):
    for carpeta, carpetas, archivos in recorrer(IGNORAR_HIGIENE):
        check.contar("carpetas")
        if carpeta.name == "__pycache__":
            check.avisos.append("%s/ -> carpeta __pycache__" % relativa(carpeta))
            carpetas[:] = []
            continue  # sus .pyc ya quedan cubiertos por el aviso de la carpeta
        for nombre in archivos:
            if nombre.lower().endswith(".pyc"):
                check.avisos.append("%s -> archivo .pyc" % relativa(carpeta / nombre))


CHECKS = [
    ("Enlaces Markdown relativos", check_enlaces),
    ("Rutas obsoletas", check_obsoletas),
    ("Frontmatter de skills y agentes", check_frontmatter),
    ("Paridad de inventario con README.md", check_inventario),
    ("Sintaxis de scripts Python", check_sintaxis),
    ("Higiene del árbol", check_higiene),
]


class AyudaEnEspanol(argparse.RawDescriptionHelpFormatter):
    def add_usage(self, usage, actions, groups, prefix=None):
        super().add_usage(usage, actions, groups, "uso: " if prefix is None else prefix)


def argumentos():
    parser = argparse.ArgumentParser(
        description="Valida la integridad del repositorio sin modificar nada.",
        epilog="Comprobaciones:\n"
        + "\n".join("  %d. %s" % (i, t) for i, (t, _) in enumerate(CHECKS, 1))
        + "\n\nCódigo de salida: 0 sin fallos; 1 con fallos (o avisos con --estricto);"
        " 2 si los argumentos son inválidos.",
        formatter_class=AyudaEnEspanol,
        add_help=False,
    )
    opciones = parser.add_argument_group("opciones")
    opciones.add_argument("-h", "--help", action="help", help="muestra esta ayuda y termina")
    opciones.add_argument("--estricto", action="store_true", help="trata las advertencias como fallos")
    opciones.add_argument("--json", action="store_true",
                          help="imprime solo un resumen JSON en lugar del texto")
    return parser.parse_args()


def main():
    for flujo in (sys.stdout, sys.stderr):
        if hasattr(flujo, "reconfigure"):
            flujo.reconfigure(encoding="utf-8", errors="replace")
    args = argumentos()

    resultados = []
    for numero, (titulo, funcion) in enumerate(CHECKS, 1):
        check = Check(numero, titulo)
        try:
            funcion(check)
        except Exception as error:  # un check roto no debe ocultar los demás
            check.fallos.append("error interno: %s: %s" % (type(error).__name__, error))
        resultados.append(check)

    fallos = sum(len(c.fallos) for c in resultados)
    avisos = sum(len(c.avisos) for c in resultados)
    codigo = 1 if fallos or (args.estricto and avisos) else 0

    if args.json:
        print(json.dumps({
            "raiz": str(RAIZ),
            "estricto": args.estricto,
            "ok": codigo == 0,
            "codigo_salida": codigo,
            "fallos": fallos,
            "avisos": avisos,
            "checks": [c.como_dict() for c in resultados],
        }, ensure_ascii=False, indent=2))
        return codigo

    print("Validación de %s" % RAIZ)
    for check in resultados:
        conteo = ", ".join("%s: %d" % (k.replace("_", " "), v) for k, v in check.revisados.items())
        print("\n[%s] %d. %s (%s)" % (check.estado, check.numero, check.titulo, conteo or "sin elementos"))
        for mensaje in check.fallos:
            print("  FALLO  %s" % mensaje)
        for mensaje in check.avisos:
            print("  AVISO  %s" % mensaje)
    print("\nResumen: %d fallo(s), %d aviso(s)%s -> %s" % (
        fallos, avisos, " [modo estricto]" if args.estricto else "",
        "OK" if codigo == 0 else "FALLO"))
    return codigo


if __name__ == "__main__":
    sys.exit(main())
