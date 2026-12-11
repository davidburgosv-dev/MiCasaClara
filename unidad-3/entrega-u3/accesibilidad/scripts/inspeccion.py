"""Inspección técnica automatizada de MiCasaClara.html (no es prueba con usuarios).
Uso: python3 -I inspeccion.py <ruta_html> <dir_salida> <axe.min.js>
"""
import json, sys, os, datetime, pathlib
from playwright.sync_api import sync_playwright

HTML, OUT, AXE = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(OUT + "/capturas", exist_ok=True)
URL = HTML if HTML.startswith("http") else pathlib.Path(HTML).resolve().as_uri()
AXE_SRC = open(AXE, encoding="utf-8").read()
res = {"fecha": datetime.datetime.now().isoformat(timespec="seconds"), "url": URL,
       "estados_axe": {}, "teclado": {}, "verificaciones": {}, "contraste": []}

CONTRAST_JS = r"""
() => {
 const lin=v=>{v/=255;return v<=0.04045?v/12.92:Math.pow((v+0.055)/1.055,2.4)};
 const parse=c=>{const m=c.match(/rgba?\(([^)]+)\)/);if(!m)return null;const p=m[1].split(',').map(s=>parseFloat(s));return {r:p[0],g:p[1],b:p[2],a:p.length>3?p[3]:1}};
 const L=c=>0.2126*lin(c.r)+0.7152*lin(c.g)+0.0722*lin(c.b);
 const blend=(f,b)=>({r:f.r*f.a+b.r*(1-f.a),g:f.g*f.a+b.g*(1-f.a),b:f.b*f.a+b.b*(1-f.a),a:1});
 const hex=c=>'#'+[c.r,c.g,c.b].map(x=>Math.round(x).toString(16).padStart(2,'0')).join('');
 const bgOf=el=>{let stack=[];for(let e=el;e;e=e.parentElement){const c=parse(getComputedStyle(e).backgroundColor);if(c&&c.a>0)stack.push(c);if(c&&c.a>=1)break}
   let base={r:255,g:255,b:255,a:1};for(let i=stack.length-1;i>=0;i--)base=blend(stack[i],base);return base};
 const out=[];const seen=new Set();
 const walker=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);
 while(walker.nextNode()){const t=walker.currentNode;if(!t.textContent.trim())continue;const el=t.parentElement;
   if(!el||el.closest('[aria-hidden="true"]'))continue;const cs=getComputedStyle(el);if(cs.visibility==='hidden'||cs.display==='none'||el.offsetParent===null&&cs.position!=='fixed')continue;
   let fg=parse(cs.color);const bg=bgOf(el);fg=blend(fg,bg);const r=(Math.max(L(fg),L(bg))+0.05)/(Math.min(L(fg),L(bg))+0.05);
   const size=parseFloat(cs.fontSize),w=parseInt(cs.fontWeight);const large=size>=24||(size>=18.66&&w>=700);
   const disabled=!!el.closest(':disabled');
   const key=hex(fg)+hex(bg)+size+w+disabled;if(seen.has(key))continue;seen.add(key);
   out.push({texto:t.textContent.trim().slice(0,40),selector:el.tagName.toLowerCase()+(el.id?'#'+el.id:'')+(el.className&&typeof el.className==='string'?'.'+el.className.split(' ').join('.'):''),
     fg:hex(fg),bg:hex(bg),ratio:Math.round(r*100)/100,px:size,peso:w,grande:large,umbral:large?3:4.5,deshabilitado:disabled,cumple:disabled?null:r>=(large?3:4.5)})}
 return out}
"""

FOCUS_JS = r"""
() => {const el=document.activeElement;if(!el||el===document.body)return {tag:'body'};
 const cs=getComputedStyle(el);const r=el.getBoundingClientRect();
 const cx=r.left+r.width/2, cy=r.top+Math.min(r.height/2,20);
 let top=document.elementFromPoint(Math.max(0,Math.min(cx,innerWidth-1)),Math.max(0,Math.min(cy,innerHeight-1)));
 const visibleInViewport=r.bottom>0&&r.top<innerHeight;
 const obscured=visibleInViewport&&top&&!(el===top||el.contains(top)||top.contains(el));
 return {tag:el.tagName.toLowerCase(),id:el.id||null,texto:(el.innerText||el.value||el.getAttribute('aria-label')||'').trim().replace(/\s+/g,' ').slice(0,45),
   outline:cs.outlineStyle+' '+cs.outlineWidth+' '+cs.outlineColor,enVista:visibleInViewport,tapadoPor:obscured?(top.closest('nav')?'nav.footer':top.tagName):null,
   y:Math.round(r.top),alto:Math.round(r.height)}}
"""

def axe(page, label):
    page.add_script_tag(content=AXE_SRC)
    r = page.evaluate("""async()=>{const r=await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}});
      return {violations:r.violations.map(v=>({id:v.id,impact:v.impact,nodes:v.nodes.map(n=>n.target.join(' '))})),passes:r.passes.length,incomplete:r.incomplete.map(v=>v.id)}}""")
    res["estados_axe"][label] = r

def contrast(page, label):
    for c in page.evaluate(CONTRAST_JS):
        c["estado"] = label
        res["contraste"].append(c)

def shot(page, name):
    page.screenshot(path=f"{OUT}/capturas/{name}.png", full_page=True)

def tab_walk(page, label, n=25, shift=False):
    seq = []
    for _ in range(n):
        page.keyboard.press("Shift+Tab" if shift else "Tab")
        f = page.evaluate(FOCUS_JS)
        seq.append(f)
    res["teclado"][label] = seq

def fill_record(page, room, title, desc, loc=""):
    page.click("#start") if page.locator("#start").count() else None
    page.click(f'[data-room="{room}"]'); page.click("#next")
    page.fill("#title", title); page.fill("#location", loc); page.fill("#description", desc); page.click("#next")
    page.click("#next")  # paso 3 sin foto
    page.click("#next")  # guardar

with sync_playwright() as p:
    b = p.chromium.launch()
    res["navegador"] = "Chromium " + b.version + " (headless, Playwright)"
    # ---------- Recorrido principal móvil 390x844 ----------
    ctx = b.new_context(viewport={"width": 390, "height": 844}, locale="es-CL", has_touch=True, accept_downloads=True)
    pg = ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    dialogs = []
    pg.on("dialog", lambda d: (dialogs.append(d.message), d.accept()))
    pg.goto(URL)
    shot(pg, "EV-AC-inicio-390"); axe(pg, "inicio"); contrast(pg, "inicio")
    tab_walk(pg, "inicio_tab", 6)
    pg.goto(URL)
    pg.click("#start"); shot(pg, "EV-paso1-390"); axe(pg, "paso1"); contrast(pg, "paso1")
    # teclado paso 1: Tab hasta Dormitorio y activar con Espacio
    tab_walk(pg, "paso1_tab", 12)
    pg.focus('[data-room="Dormitorio"]'); pg.keyboard.press("Space")
    res["verificaciones"]["espacio_activa_habitacion"] = pg.get_attribute('[data-room="Dormitorio"]', "aria-pressed")
    res["verificaciones"]["foco_tras_seleccion"] = pg.evaluate(FOCUS_JS)
    shot(pg, "EV-paso1-seleccion-390"); contrast(pg, "paso1_sel")
    pg.focus("#next"); pg.keyboard.press("Enter")
    pg.click("#next")  # sin datos -> error
    res["verificaciones"]["error_paso2"] = {"texto": pg.inner_text("#error"), "foco": pg.evaluate(FOCUS_JS)}
    shot(pg, "EV-paso2-error-390"); axe(pg, "paso2_error"); contrast(pg, "paso2_error")
    pg.fill("#title", "Grieta en muro"); pg.fill("#description", "Grieta fina de unos 30 cm sobre el enchufe.")
    tab_walk(pg, "paso2_tab", 8)
    pg.click("#next"); shot(pg, "EV-paso3-390"); axe(pg, "paso3"); contrast(pg, "paso3")
    pg.click("#next"); shot(pg, "EV-paso4-revision-390"); axe(pg, "paso4"); contrast(pg, "paso4")
    # HE-02: corregir el título desde la revisión
    before = pg.inner_text("main")
    clicks = 0
    has_edit = pg.locator("main button", has_text="Editar").count()
    pg.click("#prev"); clicks += 1  # paso 3
    pg.click("#prev"); clicks += 1  # paso 2
    pg.fill("#title", "Grieta en muro del dormitorio")
    pg.click("#next"); clicks += 1; pg.click("#next"); clicks += 1
    res["verificaciones"]["HE-02_correccion_desde_revision"] = {
        "botones_editar_en_revision": has_edit, "pulsaciones_navegacion_para_corregir_titulo": clicks,
        "datos_conservados": "Grieta fina de unos 30 cm" in pg.inner_text("main"),
        "titulo_actualizado": "Grieta en muro del dormitorio" in pg.inner_text("main")}
    pg.click("#next")
    shot(pg, "EV-exito-390"); axe(pg, "exito"); contrast(pg, "exito")
    res["verificaciones"]["foco_exito"] = pg.evaluate(FOCUS_JS)
    pg.click("#all"); shot(pg, "EV-mis-registros-390"); axe(pg, "registros"); contrast(pg, "registros")
    # HE-03/HE-05 exportación
    txt0 = pg.inner_text("main")
    with pg.expect_download() as dl:
        pg.click("#export")
    d = dl.value
    res["verificaciones"]["HE-05_exportacion"] = {"archivo": d.suggested_filename,
        "mensaje_en_interfaz_tras_exportar": pg.inner_text("main") != txt0,
        "etiqueta_boton": pg.inner_text("#export")}
    pg.click("[data-view]"); shot(pg, "EV-detalle-390"); axe(pg, "detalle"); contrast(pg, "detalle")
    res["verificaciones"]["HE-01_acciones_en_detalle"] = pg.locator("main button").all_inner_texts()
    tab_walk(pg, "detalle_tab", 6)
    # HE-06 eliminar
    pg.click("#remove")
    res["verificaciones"]["HE-06_eliminacion"] = {"dialogo": dialogs[-1] if dialogs else None,
        "pantalla_despues": pg.inner_text("h1"), "mensaje_o_deshacer": ("eliminad" in pg.inner_text("main").lower()) or pg.locator("text=Deshacer").count() > 0}
    pg.click('[data-nav="help"]'); shot(pg, "EV-ayuda-390"); axe(pg, "ayuda"); contrast(pg, "ayuda")
    res["verificaciones"]["ayuda_menciona_exportar"] = "export" in pg.inner_text("main").lower()
    # Estado deshabilitado del botón exportar (lista vacía)
    pg.click('[data-nav="records"]'); contrast(pg, "registros_vacio"); shot(pg, "EV-mis-registros-vacio-390")
    # abandono con borrador (confirmación)
    dialogs.clear()
    pg.click('[data-nav="home"]'); pg.click("#start"); pg.click('[data-room="Baño"]'); pg.click('[data-nav="help"]')
    res["verificaciones"]["aviso_abandono_borrador"] = dialogs[:]
    res["errores_js"] = errs
    ctx.close()

    # ---------- Lista larga: foco tapado por barra fija y ausencia de búsqueda ----------
    ctx = b.new_context(viewport={"width": 390, "height": 844}, locale="es-CL")
    pg = ctx.new_page(); pg.goto(URL)
    seed = [{"id": f"seed-{i}", "room": r, "title": t, "description": "Dato ficticio de prueba.", "location": "", "photoName": "", "date": "01-12-2026", "status": "Registrado localmente"}
            for i, (r, t) in enumerate([("Baño", "Filtración junto a ducha"), ("Cocina", "Mueble descuadrado"), ("Dormitorio", "Grieta en muro"),
                                         ("Sala de estar", "Enchufe suelto"), ("Baño", "Silicona incompleta"), ("Patio / exterior", "Pintura descascarada"),
                                         ("Dormitorio", "Puerta roza el piso"), ("Cocina", "Llave gotea"), ("Otro espacio", "Mancha en cielo"), ("Baño", "Espejo suelto")])]
    pg.evaluate("s=>localStorage.setItem('micasa_clara_v1',JSON.stringify(s))", seed)
    pg.reload(); pg.click('[data-nav="records"]')
    shot(pg, "EV-HE-04-lista-10-registros-390")
    res["verificaciones"]["HE-04_lista_larga"] = {"registros": 10, "campos_busqueda": pg.locator("input[type=search], input").count(),
        "orden_mostrado": pg.locator(".item strong").all_inner_texts()}
    pg.evaluate("window.scrollTo(0,0)"); pg.focus("main h1")
    tab_walk(pg, "lista_larga_tab", 13)
    tab_walk(pg, "lista_larga_shift_tab", 6, shift=True)
    ctx.close()

    # ---------- HE-07: datos dañados en almacenamiento ----------
    ctx = b.new_context(viewport={"width": 390, "height": 844}, locale="es-CL")
    pg = ctx.new_page(); pg.on("dialog", lambda d: d.accept()); pg.goto(URL)
    corrupt = '[{"id":"x1","room":"Baño","title":"Registro previo","description":"texto"},'  # JSON truncado
    pg.evaluate("v=>localStorage.setItem('micasa_clara_v1',v)", corrupt); pg.reload()
    shot(pg, "EV-HE-07-inicio-con-datos-danados-390")
    home_txt = pg.inner_text("main")
    fill_record(pg, "Cocina", "Prueba tras daño", "Registro ficticio.")
    after = pg.evaluate("()=>localStorage.getItem('micasa_clara_v1')")
    res["verificaciones"]["HE-07_lectura_fallida"] = {"valor_inicial_daniado": corrupt,
        "inicio_muestra": [l for l in home_txt.splitlines() if "registros" in l.lower()],
        "aviso_de_error_visible": any(w in home_txt.lower() for w in ["no se pudo", "error", "recuperar"]),
        "valor_tras_guardar_nuevo": after, "datos_previos_sobrescritos": "Registro previo" not in after}
    ctx.close()

    # ---------- Escritorio y texto al 200 % ----------
    ctx = b.new_context(viewport={"width": 1280, "height": 900}, locale="es-CL")
    pg = ctx.new_page(); pg.goto(URL); shot(pg, "EV-inicio-1280"); axe(pg, "inicio_1280")
    ctx.close()
    ctx = b.new_context(viewport={"width": 320, "height": 640}, locale="es-CL")
    pg = ctx.new_page(); pg.goto(URL)
    pg.add_style_tag(content=":root{font-size:32px!important}")
    MEAS = """()=>{window.scrollTo(0,document.documentElement.scrollHeight);const n=document.querySelector('#next')||document.querySelector('#all');
      const f=document.querySelector('nav.footer').getBoundingClientRect();const r=n.getBoundingClientRect();
      const top=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);
      return {boton:n.innerText,boton_top:Math.round(r.top),boton_bottom:Math.round(r.bottom),footer_top:Math.round(f.top),footer_alto:Math.round(f.height),
        alto_viewport:innerHeight,solapado:r.bottom>f.top,elemento_en_centro_del_boton:top?(top.closest('nav')?'nav.footer':top.tagName+'#'+top.id):null,
        desborde_horizontal:document.documentElement.scrollWidth>innerWidth}}"""
    out = {}
    for fs in ["16px", "24px", "32px"]:
        pg.goto(URL); pg.add_style_tag(content=":root{font-size:%s!important}" % fs)
        pg.evaluate("document.querySelector('#start').click()"); pg.evaluate("document.querySelector('[data-room=\"Baño\"]').click()")
        pg.evaluate("document.querySelector('#next').click()")
        out[fs] = pg.evaluate(MEAS)
        if fs == "32px":
            shot(pg, "EV-AC-texto-200-paso2-320")
            pg.screenshot(path=f"{OUT}/capturas/EV-AC-texto-200-paso2-320-viewport.png")
    res["verificaciones"]["texto_ampliado_320x640_paso2"] = out
    ctx.close(); b.close()

json.dump(res, open(f"{OUT}/inspeccion.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok")
