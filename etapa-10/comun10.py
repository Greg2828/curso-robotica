"""Piezas comunes a los cuadernos de la etapa 10. Se añaden detrás de TALLER y DIECISEIS (herramientas/cuaderno.py) y de los
bloques de las etapas anteriores. Si cambias algo aquí, regenera los cuadernos que lo lleven."""

# ------------------------------------------------------------------ El mando: cuatro números, diez veces por segundo (desde 10.1). Detrás de LLEGAR, VIAJAR, COGIDAS (etapa 7) y PIEZAS (etapa 8)
MANDO = '''
# --- El mando. A la mano se le dan órdenes de cuatro números, diez veces por segundo: x, y, alto (milímetros) y cuánto cierra (de 0 a 1) ---
HZ, INICIO, BIEN_DEJADA = 10, np.array([330.0, -130.0, 205.0, 0.0]), 20      # órdenes por segundo; dónde empieza la mano; y a cuántos milímetros de la marca vale
DIAMETROS = np.array([50])                                   # en esta etapa, una sola pieza, de 50 mm
montar_puesto()
CERRADA = postura_para(50)
AVANZA = -CERRADA[16]                                        # la palma avanza estos milímetros de más, para apretar la pieza contra ella (P7.2)
ojito = mujoco.Renderer(modelo, height=48, width=64)         # las fotos que se guardan son pequeñas: 48 filas y 64 columnas
ojito.scene.flags[mujoco.mjtRndFlag.mjRND_REFLECTION] = ojito.scene.flags[mujoco.mjtRndFlag.mjRND_SHADOW] = False

def hacia_de(x, y):
    """Hacia dónde mira la palma: siempre hacia fuera, alejándose del brazo."""
    return np.degrees(np.arctan2(y, x - 150))

def obedecer(orden, vistas=None):
    """Cumple una orden: una décima de segundo. El brazo busca la postura (P8.1) y los dedos van a medio camino entre abierta y cerrada."""
    x, y, alto, cierra = orden
    sale = datos.ctrl[:22].copy()
    final, _ = imaginar(lambda: llevar(np.degrees(sale[:6]), *meta(x, y, alto, hacia_de(x, y)), pasos=6))
    dedos = np.clip(ABIERTA + cierra * (CERRADA[:16] - ABIERTA), *LIMITES.T)
    va, pasos = np.radians(np.concatenate([cerca_de(np.degrees(sale[:6]), final), dedos])), round(1 / HZ / modelo.opt.timestep)
    for paso in range(1, pasos + 1):
        datos.ctrl[:22] = sale + (va - sale) * paso / pasos
        mujoco.mj_step(modelo, datos)
    if vistas is not None:
        vistas.append(foto())

poner_pieza(None, 0, 0)
SALIDA = posturas_para([*INICIO[:3], hacia_de(*INICIO[:2])])[0]

def empezar_demo(x, y):
    """La mano en su sitio de empezar, y la pieza de pie en (x, y)."""
    empezar_en(SALIDA)
    poner_pieza(0, x, y)
    mujoco.mj_forward(modelo, datos)

def lo_que_siente():
    """Lo que sabe el cuerpo de sí mismo: dónde está la mano (x, y, alto) y cuánto están cerrados los dedos, de 0 a 1. Sale de los sensores de las articulaciones."""
    dedos, cierre = np.degrees(datos.qpos[6:22]) - ABIERTA, CERRADA[:16] - ABIERTA
    return np.array([*la_mano()[0], dedos @ cierre / (cierre @ cierre)])

def lo_que_ve():
    """La foto pequeña del ojo de la palma."""
    ojito.update_scene(datos, "ojo")
    return ojito.render().copy()

def como_ha_quedado():
    """Espera medio segundo y mide: a cuántos milímetros de la marca está la pieza, y cuántos grados se inclina."""
    for paso in range(250):
        mujoco.mj_step(modelo, datos)
    donde, inclinada = la_pieza(0)
    return np.linalg.norm(donde[:2] - DEJAR), inclinada
'''

# ------------------------------------------------------------------ El experto: un programa que hace la tarea entera (desde 10.1). Detrás de MANDO
EXPERTO = '''
# --- El experto: una máquina de estados como la de P8.5, dicha con el mando de cuatro números ---
def girando(x, y):
    """El mismo sitio, dicho de otra forma: a cuánto del centro (150, 0) y hacia dónde. Así la mano viaja en arco y no se choca con el brazo."""
    return np.hypot(x - 150, y), np.arctan2(y, x - 150)

def experto(x, y, prisa=1.0, alto=125, vuelve=False, espera=1.0):
    """Todas las órdenes para coger la pieza que está en (x, y) y dejarla en la marca. Con `vuelve`, acaba donde empezó, y espera ahí."""
    (lejos, giro), (lejos_marca, giro_marca) = girando(x, y), girando(*DEJAR)
    coge, deja = lejos + AVANZA, lejos_marca + AVANZA
    camino = [(*girando(*INICIO[:2]), INICIO[2], 0, 0),      # lejos, giro, alto, cierra y segundos para llegar ahí
              (coge - 120, giro, 85, 0, 1.0), (coge, giro, 85, 0, 0.8), (coge, giro, 85, 1, 0.6), (coge, giro, 85, 1, 0.2), (coge, giro, alto, 1, 0.4),
              (deja, giro_marca, alto, 1, 1.8), (deja, giro_marca, 86, 1, 0.5), (deja, giro_marca, 86, 0, 0.5), (deja - 120, giro_marca, 86, 0, 0.8)]
    if vuelve:
        camino += [(*girando(*INICIO[:2]), INICIO[2], 0, 1.4), (*girando(*INICIO[:2]), INICIO[2], 0, espera)]
    ordenes = []
    for antes, luego in zip(np.array(camino), np.array(camino)[1:]):
        cuantas = max(1, round(luego[4] / prisa * HZ))
        for n in range(1, cuantas + 1):
            lejos, giro, sube, cierra, _ = antes + suave(n / cuantas) * (luego - antes)
            ordenes.append([150 + lejos * np.cos(giro), lejos * np.sin(giro), sube, cierra])
    return np.array(ordenes)
'''

# ------------------------------------------------------------------ El lienzo: llevar la mano con el ratón, y pasar el trazo a órdenes (10.1). Detrás de MANDO
LIENZO = '''
# --- El lienzo: la mesa vista desde arriba. Llevas la mano con el ratón, y al final sale un texto para copiar ---
import re
from IPython.display import HTML
ESCALA, IZQUIERDA, ARRIBA = 0.6, 620, 820                    # píxeles por milímetro; y qué hay en la esquina de arriba: y = 620, x = 820
BAJA, CIERRA, ABRE = 8, 11, 9                                # décimas de segundo que tarda la mano sola en bajar, en cerrar y levantar, y en posar y abrir
DIBUJO = r"""
<div id="ID" style="font-family:sans-serif;max-width:680px;color:#222;background:#fff;padding:8px">
<div class="dice" style="font-size:15px;font-weight:bold;min-height:38px"></div>
<canvas width="660" height="500" style="border:1px solid #999;cursor:crosshair;touch-action:none;max-width:100%"></canvas><br>
<button class="otra">Repetir esta pieza</button> <button class="todo">Empezar de nuevo</button> <button class="copia">Copiar el texto</button>
<textarea readonly rows="3" style="width:100%;font-size:11px" placeholder="Aquí saldrá el texto, cuando acabes las piezas"></textarea></div>
<script>(function(){
const caja=document.getElementById("ID"),lienzo=caja.querySelector("canvas"),p=lienzo.getContext("2d"),dice=caja.querySelector(".dice"),texto=caja.querySelector("textarea");
const sitios=SITIOS,E=ESCALA,IZ=IZQUIERDA,AR=ARRIBA,marca=MARCA,inicio=INICIO,tope=40*E,cerca=30*E;
const px=(x,y)=>[(IZ-y)*E,(AR-x)*E],centro=px(150,0);
let n=0,hechas=[],mano,pieza,raton,fase,cuenta,cerrada,lleva,trazo;
function empieza(){mano=px(inicio[0],inicio[1]);raton=mano.slice();pieza=n<sitios.length?px(sitios[n][0],sitios[n][1]):null;fase="espera";cuenta=0;cerrada=0;lleva=false;trazo=[];
 dice.textContent=pieza?`Pieza ${n+1} de ${sitios.length}. Haz clic en la mano para empezar`:"¡Ya están todas! Copia el texto y pégalo en la celda de abajo";
 texto.value=hechas.join("|");pinta();}
function circulo(c,r,color){p.beginPath();p.arc(c[0],c[1],r,0,7);p.fillStyle=color;p.fill();}
function pinta(){p.fillStyle="#eef2f6";p.fillRect(0,0,660,500);p.strokeStyle="#d5dde5";p.lineWidth=1;
 for(let k=0;k<660;k+=60){p.beginPath();p.moveTo(k,0);p.lineTo(k,500);p.moveTo(0,k);p.lineTo(660,k);p.stroke();}
 circulo(px(0,0),36,"#8a94a0");p.fillStyle="#fff";p.font="12px sans-serif";p.textAlign="center";p.fillText("brazo",px(0,0)[0],px(0,0)[1]+4);
 circulo(px(marca[0],marca[1]),30,"#f2c21a");
 if(trazo.length){p.beginPath();trazo.forEach((q,i)=>i?p.lineTo(q[0],q[1]):p.moveTo(q[0],q[1]));p.strokeStyle="#0f8a5f";p.lineWidth=2;p.stroke();}
 if(pieza)circulo(pieza,15,"#0d26ff");
 const g=Math.atan2(mano[1]-centro[1],mano[0]-centro[0]);p.save();p.translate(mano[0],mano[1]);p.rotate(g);p.strokeStyle="#333";p.lineWidth=7;p.lineCap="round";p.beginPath();
 if(cerrada){p.arc(0,0,21,0.5,5.8);}else{p.moveTo(20,-50);p.lineTo(-20,-22);p.lineTo(-20,22);p.lineTo(25,42);}p.stroke();p.restore();}
function latido(){if(!document.body.contains(caja)){clearInterval(reloj);return;}if(fase==="espera")return;
 if(cuenta>0){cuenta--;if(cuenta===0){if(fase==="baja"){fase="busca";dice.textContent="Acércate por detrás, con la mano abierta mirando a la pieza. Clic para cerrar";}
  else if(fase==="cierra"){fase="lleva";dice.textContent="Llévala al círculo amarillo. Clic para dejarla";}
  else if(fase==="abre"){fase="atras";cuenta=12;dice.textContent="Aparta la mano hacia atrás";}
  else if(fase==="atras"){const falta=Math.hypot(pieza[0]-px(...marca)[0],pieza[1]-px(...marca)[1])/E;hechas.push(trazo.map(q=>q.map(Math.round).join(",")).join(";"));n++;empieza();
   dice.textContent=`La has dejado a unos ${Math.round(falta)} mm de la marca. `+dice.textContent;return;}}}
 if(fase==="busca"||fase==="lleva"||fase==="atras"){let dx=raton[0]-mano[0],dy=raton[1]-mano[1],d=Math.hypot(dx,dy),f=d>tope?tope/d:1;mano=[mano[0]+f*dx,mano[1]+f*dy];if(lleva)pieza=mano.slice();}
 trazo.push([mano[0],mano[1],cerrada]);pinta();}
const reloj=setInterval(latido,100);
function donde(e){const r=lienzo.getBoundingClientRect();return[(e.clientX-r.left)*660/r.width,(e.clientY-r.top)*500/r.height];}
lienzo.addEventListener("pointermove",e=>{raton=donde(e);});
lienzo.addEventListener("pointerdown",e=>{raton=donde(e);if(!pieza)return;
 if(fase==="espera"&&Math.hypot(raton[0]-mano[0],raton[1]-mano[1])<45){fase="baja";cuenta=BAJA;dice.textContent="Bajando…";}
 else if(fase==="busca"){if(Math.hypot(pieza[0]-mano[0],pieza[1]-mano[1])>cerca){dice.textContent="Ahí cerraría en el aire. Acércate más y haz clic otra vez";return;}cerrada=1;lleva=true;fase="cierra";cuenta=CIERRA;dice.textContent="Cerrando y levantando…";}
 else if(fase==="lleva"){cerrada=0;lleva=false;fase="abre";cuenta=ABRE;dice.textContent="Posándola y abriendo…";}});
caja.querySelector(".otra").onclick=()=>empieza();
caja.querySelector(".todo").onclick=()=>{n=0;hechas=[];empieza();};
caja.querySelector(".copia").onclick=()=>{texto.focus();texto.select();try{navigator.clipboard.writeText(texto.value).catch(()=>document.execCommand("copy"));}catch(e){document.execCommand("copy");}};
empieza();})();</script>"""

def lienzo(sitios):
    """El dibujo para llevar la mano con el ratón, con la pieza en cada uno de esos sitios."""
    pagina = DIBUJO
    for nombre, valor in {"ID": f"lienzo{time.time_ns()}", "SITIOS": np.round(sitios).tolist(), "ESCALA": ESCALA, "IZQUIERDA": IZQUIERDA, "ARRIBA": ARRIBA, "MARCA": DEJAR.tolist(),
                          "INICIO": INICIO[:2].tolist(), "BAJA": BAJA, "CIERRA": CIERRA, "ABRE": ABRE}.items():
        pagina = re.sub(rf"\\b{nombre}\\b", str(valor), pagina)
    return HTML(pagina)

def leer_trazos(texto):
    """Del texto del lienzo a tablas: una por pieza, con columna, fila y si está cerrada (1) o abierta (0)."""
    return [np.array([[float(numero) for numero in punto.split(",")] for punto in trazo.split(";")]) for trazo in texto.strip().split("|") if trazo.strip()]

def con_alto_y_cierre(sitios, cerrada):
    """Lo que pone la máquina: bajar al empezar; cerrar y levantar; posar y abrir. La persona solo ha dicho por dónde y cuándo."""
    ordenes, desde = [], 0
    for n, (x, y) in enumerate(sitios):
        if n and cerrada[n] != cerrada[n - 1]:
            desde = n                                        # acaba de haber un clic
        va = n - desde + 1                                   # décimas de segundo desde el último clic
        if not cerrada[:n + 1].any():
            alto, cierra = 205 - 120 * suave(min(va / BAJA, 1)), 0
        elif cerrada[n]:
            alto, cierra = 85 + 40 * suave(np.clip((va - 7) / 4, 0, 1)), suave(min(va / 6, 1))
        else:
            alto, cierra = 125 - 39 * suave(min(va / 4, 1)), 1 - suave(np.clip((va - 4) / 5, 0, 1))
        ordenes.append([x, y, alto, cierra])
    return np.array(ordenes)
'''

# ------------------------------------------------------------------ Cinco trazos de ejemplo, hechos en el lienzo por un ratón simulado, con temblor y curvas (10.1)
EJEMPLO = '''
# --- Trazos de ejemplo, por si no quieres dibujar los tuyos ahora. Los ha hecho un ratón simulado, que tiembla y duda como una persona ---
EJEMPLO = "450,294,0;450,294,0;450,294,0;450,294,0;450,294,0;450,294,0;450,294,0;451,297,0;451,297,0;451,297,0;455,293,0;458,287,0;470,268,0;482,247,0;495,227,0;503,204,0;513,182,0;521,160,0;525,149,0;525,148,0;525,147,0;525,146,0;525,145,0;526,140,0;528,135,0;531,125,0;534,116,0;536,109,0;539,101,0;541,97,0;542,92,0;543,89,0;542,89,0;543,89,0;543,89,0;543,89,0;543,89,0;543,89,1;543,89,1;543,89,1;543,89,1;543,89,1;543,89,1;543,89,1;543,89,1;543,89,1;543,89,1;543,89,1;543,89,1;543,89,1;542,89,1;538,88,1;529,85,1;512,82,1;500,79,1;476,75,1;452,71,1;429,68,1;405,67,1;381,65,1;357,65,1;333,65,1;309,66,1;291,66,1;288,67,1;288,66,1;287,67,1;285,68,1;274,78,1;265,85,1;246,100,1;228,115,1;210,131,1;191,146,1;173,162,1;154,177,1;136,192,1;118,208,1;100,222,1;98,223,1;97,224,1;97,224,1;97,224,1;97,224,0;97,224,0;97,224,0;97,224,0;97,224,0;97,224,0;97,224,0;97,224,0;97,224,0;97,224,0;97,224,0;96,224,0;98,226,0;100,229,0;112,233,0;126,239,0;133,244,0;146,252,0;157,259,0;161,261,0|450,294,0;450,294,0;450,294,0;450,294,0;450,294,0;450,294,0;450,294,0;447,295,0;447,295,0;447,294,0;448,292,0;450,286,0;456,272,0;460,264,0;466,246,0;473,225,0;475,214,0;479,195,0;481,183,0;482,173,0;485,171,0;484,170,0;483,170,0;484,167,0;484,166,0;488,159,0;492,150,0;494,144,0;498,132,0;503,121,0;504,117,0;506,108,0;507,103,0;508,100,0;508,99,0;508,99,0;508,99,0;508,99,0;508,99,1;508,99,1;508,99,1;508,99,1;508,99,1;508,99,1;508,99,1;508,99,1;508,99,1;508,99,1;508,99,1;508,99,1;508,99,1;508,99,1;508,98,1;506,99,1;496,98,1;480,97,1;471,95,1;447,92,1;423,90,1;399,87,1;375,85,1;351,84,1;327,81,1;309,78,1;292,77,1;284,77,1;282,78,1;280,78,1;280,79,1;280,79,1;273,84,1;261,92,1;243,107,1;225,123,1;206,137,1;187,151,1;168,167,1;150,182,1;131,197,1;113,213,1;101,224,1;98,226,1;97,226,1;97,226,1;97,226,1;97,226,0;97,226,0;97,226,0;97,226,0;97,226,0;97,226,0;97,226,0;97,226,0;97,226,0;97,226,0;97,226,0;97,226,0;103,229,0;107,232,0;119,239,0;132,246,0;140,251,0;154,259,0;163,264,0;166,265,0|450,294,0;450,294,0;450,294,0;450,294,0;450,294,0;450,294,0;450,294,0;451,296,0;451,296,0;451,296,0;451,296,0;452,291,0;447,278,0;446,270,0;444,250,0;443,234,0;443,225,0;444,215,0;445,208,0;446,206,0;445,207,0;448,206,0;450,200,0;451,191,0;454,186,0;460,177,0;465,165,0;468,160,0;471,153,0;473,147,0;472,147,0;473,147,0;473,147,0;473,147,0;473,147,0;473,147,0;473,147,1;473,147,1;473,147,1;473,147,1;473,147,1;473,147,1;473,147,1;473,147,1;473,147,1;473,147,1;473,147,1;473,147,1;473,147,1;473,146,1;472,146,1;463,144,1;445,139,1;434,136,1;410,132,1;394,129,1;371,126,1;347,123,1;323,123,1;305,124,1;292,126,1;288,127,1;287,126,1;286,128,1;283,131,1;280,133,1;263,141,1;252,148,1;231,159,1;209,170,1;187,180,1;166,191,1;145,202,1;123,212,1;106,220,1;102,222,1;101,222,1;101,222,1;101,222,1;101,222,1;101,222,1;101,222,0;101,222,0;101,222,0;101,222,0;101,222,0;101,222,0;101,222,0;101,222,0;101,222,0;101,222,0;101,222,0;101,222,0;99,222,0;104,225,0;114,230,0;120,234,0;133,243,0;148,251,0;154,254,0;164,260,0|450,294,0;450,294,0;450,294,0;450,294,0;450,294,0;450,294,0;450,294,0;452,291,0;452,291,0;452,288,0;451,287,0;454,277,0;463,262,0;468,250,0;478,229,0;492,209,0;503,193,0;512,179,0;518,173,0;519,171,0;519,171,0;519,170,0;520,166,0;522,160,0;522,155,0;525,145,0;527,132,0;528,127,0;530,116,0;532,107,0;533,102,0;534,95,0;535,95,0;534,95,0;534,95,0;534,95,0;534,95,1;534,95,1;534,95,1;534,95,1;534,95,1;534,95,1;534,95,1;534,95,1;534,95,1;534,95,1;534,95,1;534,95,1;534,95,1;534,96,1;530,94,1;520,93,1;499,90,1;486,88,1;462,86,1;438,83,1;414,80,1;391,77,1;367,72,1;343,68,1;320,63,1;296,59,1;289,56,1;287,56,1;287,58,1;279,62,1;274,68,1;257,84,1;243,98,1;225,114,1;207,130,1;189,146,1;171,161,1;153,177,1;135,193,1;117,208,1;99,223,1;99,223,1;99,223,1;99,223,0;99,223,0;99,223,0;99,223,0;99,223,0;99,223,0;99,223,0;99,223,0;99,223,0;99,223,0;99,223,0;100,224,0;102,226,0;104,227,0;114,231,0;126,239,0;133,244,0;147,250,0;157,260,0;164,264,0|450,294,0;450,294,0;450,294,0;450,294,0;450,294,0;450,294,0;450,294,0;454,288,0;454,288,0;454,288,0;458,283,0;468,269,0;483,250,0;492,232,0;500,210,0;502,186,0;503,162,0;502,143,0;501,136,0;501,135,0;501,134,0;505,131,0;514,126,0;519,121,0;531,112,0;543,100,0;550,96,0;558,89,0;562,84,0;563,84,0;563,84,0;563,84,0;563,84,0;563,84,1;563,84,1;563,84,1;563,84,1;563,84,1;563,84,1;563,84,1;563,84,1;563,84,1;563,84,1;563,84,1;563,84,1;563,84,1;562,83,1;556,80,1;543,79,1;533,79,1;511,74,1;487,71,1;466,68,1;442,69,1;418,71,1;394,74,1;371,78,1;347,84,1;324,89,1;301,95,1;300,96,1;301,94,1;300,95,1;299,96,1;292,100,1;280,108,1;272,112,1;251,125,1;231,139,1;211,151,1;191,164,1;170,177,1;150,190,1;130,203,1;112,215,1;108,219,1;100,223,1;98,224,1;98,225,1;98,225,1;98,225,1;98,225,0;98,225,0;98,225,0;98,225,0;98,225,0;98,225,0;98,225,0;98,225,0;98,225,0;98,225,0;98,225,0;100,225,0;104,227,0;108,230,0;119,238,0;133,245,0;139,249,0;152,257,0;161,263,0;165,266,0"
'''

# ------------------------------------------------------------------ Una mano humana de palitos y la LEAP, las dos sin moverse de la palma (C10.1). Solo necesita TALLER
MANO_HUMANA = '''
# --- Dos manos: una humana, de palitos, con medidas de adulto; y la LEAP. En las dos, x va hacia los dedos, y hacia el anular, y z sale de la palma ---
HUESOS = {"indice": (45, 26, 23), "corazon": (50, 30, 24), "anular": (46, 29, 24), "pulgar": (46, 34, 30)}       # milímetros, de la base a la yema
NUDILLOS = {"indice": (0, -22, 0), "corazon": (3, 0, 0), "anular": (-2, 20, 0), "pulgar": (-65, -28, 15)}
DE_LA_LEAP = {"indice": "if_tip", "corazon": "mf_tip", "anular": "rf_tip", "pulgar": "th_tip"}

def plano_humano():
    """El plano de la mano de palitos, escrito como los de la etapa 1."""
    palito = lambda largo: f'<geom type="capsule" size="0.007" fromto="0 0 0 {largo / 1000} 0 0" rgba="0.9 0.7 0.58 1"/>'
    dedos = ""
    for dedo, (uno, dos, tres) in HUESOS.items():
        x, y, z = np.array(NUDILLOS[dedo]) / 1000
        gira = "0 0 1" if dedo == "pulgar" else "0 -1 0"
        base = '<joint axis="-1 0 0"/><joint axis="0 0 1"/><body euler="0 0 -50">' if dedo == "pulgar" else '<joint axis="0 0 1"/><joint axis="0 -1 0"/><body>'
        dedos += (f'<body pos="{x} {y} {z}">{base}{palito(uno)}<body name="{dedo} 1" pos="{uno / 1000} 0 0"><joint axis="{gira}"/>{palito(dos)}<body name="{dedo} 2" pos="{dos / 1000} 0 0"><joint axis="{gira}"/>'
                  f'{palito(tres)}<geom name="{dedo}" type="sphere" size="0.008" pos="{tres / 1000} 0 0" rgba="0.85 0.45 0.4 1"/></body></body></body></body>')
        dedos += f'<geom type="capsule" size="0.009" fromto="-0.092 0 0 {x} {y} {z}" rgba="0.9 0.7 0.58 1"/>'
    return f'<mujoco><worldbody><light pos="0.3 -0.6 0.8" dir="-0.3 0.6 -0.8"/><body>{dedos}</body></worldbody></mujoco>'

persona, robot = mujoco.MjModel.from_xml_string(plano_humano()), modelo
de_persona, de_robot = mujoco.MjData(persona), mujoco.MjData(robot)
TOPES = np.degrees(robot.jnt_range[:16])
NUDILLO_LEAP = np.array([-7.0, 37.0, 19.0])                  # el nudillo del corazón, desde el centro de la palma

def yemas_persona(angulos):
    """Pone la mano de palitos con esos 16 ángulos. Devuelve dónde están las cuatro yemas (milímetros, desde el nudillo del corazón)."""
    de_persona.qpos[:] = np.radians(angulos)
    mujoco.mj_forward(persona, de_persona)
    return np.array([1000 * de_persona.geom(dedo).xpos for dedo in HUESOS]) - NUDILLOS["corazon"]

def yemas_robot(angulos):
    """Lo mismo, con la LEAP."""
    de_robot.qpos[:16] = np.radians(angulos)
    mujoco.mj_forward(robot, de_robot)
    return np.array([1000 * (de_robot.geom(yema).xpos - de_robot.body("palm").xpos) for yema in DE_LA_LEAP.values()]) - NUDILLO_LEAP

def hueco_entre(mano, uno="indice", otro="pulgar"):
    """El aire que queda entre dos yemas, de piel a piel, en milímetros. Negativo: se aplastan."""
    plano, estado = (persona, de_persona) if mano == "persona" else (robot, de_robot)
    nombres = [uno, otro] if mano == "persona" else [DE_LA_LEAP[uno], DE_LA_LEAP[otro]]
    return 1000 * mujoco.mj_geomDistance(plano, estado, plano.geom(nombres[0]).id, plano.geom(nombres[1]).id, 0.3, np.zeros(6))

COMODA = np.array([30, 0, 40, 30] * 3 + [80, 10, 30, 30], float)

def acercar(lo_que_falta, pasos=12):
    """Busca los 16 ángulos de la LEAP que dejan lo que falta lo más cerca posible de cero. Es lo de P8.1: prueba qué cambia cada motor, y da el paso que más arregla."""
    angulos = COMODA.copy()
    todo = lambda como: np.concatenate([np.ravel(lo_que_falta(yemas_robot(como))), 0.02 * (como - COMODA)])       # y, a igualdad, una postura cómoda
    for paso in range(pasos):
        falta = todo(angulos)
        cambia = np.array([(todo(angulos + 0.5 * motor) - falta) / 0.5 for motor in np.eye(16)]).T
        angulos = np.clip(angulos - np.clip(np.linalg.lstsq(cambia, falta, rcond=None)[0], -15, 15), *TOPES.T)
    yemas_robot(angulos)
    return angulos

def retratos(mano, posturas):
    """Una foto de esa mano, de lado, en cada postura."""
    plano, estado, poner = (persona, de_persona, yemas_persona) if mano == "persona" else (robot, de_robot, yemas_robot)
    salen, camara = [], mujoco.MjvCamera()
    with mujoco.Renderer(plano, height=300, width=300) as retratista:
        for postura in posturas:
            poner(postura)
            camara.lookat[:] = [-0.01, -0.02, 0.03] if mano == "persona" else estado.body("palm").xpos + [0.0, 0.01, 0.05]
            camara.distance, camara.azimuth, camara.elevation = 0.36 if mano == "persona" else 0.45, 90, -15
            retratista.update_scene(estado, camara)
            salen.append(retratista.render().copy())
    return salen

# --- Siete gestos de la mano humana: de la pinza cerrada a 60 milímetros de hueco entre índice y pulgar ---
GESTOS = np.array([[-17.1, 30.0, 66.1, 42.2, -20.0, 25.4, 74.6, 47.9, -20.0, 24.2, 71.0, 42.4, 89.4, -24.8, 52.4, 54.5],
                   [-13.3, 30.0, 61.6, 39.1, -17.9, 24.9, 70.7, 45.5, -16.3, 24.4, 66.7, 39.6, 89.0, -28.4, 56.8, 59.6],
                   [-10.7, 30.6, 56.7, 35.5, -14.6, 24.9, 66.4, 42.8, -13.5, 25.0, 62.1, 36.5, 88.5, -31.8, 61.0, 64.5],
                   [-8.7, 31.8, 51.2, 31.4, -12.2, 25.3, 61.9, 39.7, -11.4, 26.2, 57.0, 32.8, 88.0, -34.9, 65.1, 69.2],
                   [-7.3, 33.9, 45.0, 26.7, -10.4, 26.3, 57.1, 36.2, -9.8, 28.0, 51.4, 28.7, 87.4, -37.8, 69.0, 73.8],
                   [-6.1, 36.9, 37.7, 21.1, -8.9, 27.7, 51.7, 32.3, -8.4, 30.5, 45.1, 24.0, 86.8, -40.0, 72.9, 78.3],
                   [-5.2, 41.8, 28.1, 14.0, -7.7, 29.9, 45.8, 27.8, -7.4, 34.0, 37.6, 18.6, 86.0, -40.0, 77.2, 80.0]])
'''

# ------------------------------------------------------------------ El archivo de P10.1: abrirlo, o rehacerlo si no está (desde 10.2). Detrás de EXPERTO, LIENZO y EJEMPLO
DEMOS = '''
# --- Lo que escribiste en P10.1: grabar demostraciones, elegir las buenas y guardarlas ---
from pathlib import Path

def carpeta_de_datos():
    """La carpeta datos/ del curso. Si el cuaderno está suelto, como en Colab, una a su lado."""
    for sitio in [Path.cwd(), *Path.cwd().parents]:
        if (sitio / "herramientas" / "cuaderno.py").exists():
            return sitio / "datos"
    return Path("datos")

def vale(lejos, inclinada):
    return lejos < BIEN_DEJADA and inclinada < 5

def grabar(ordenes, x, y):
    """Hace una demostración y la apunta: foto y sentidos de ANTES de obedecer, y la orden. Y dice si ha salido bien."""
    empezar_demo(x, y)
    ordenes, fotos, siente = np.asarray(ordenes, np.float32), [], []
    for orden in ordenes:
        fotos.append(lo_que_ve())
        siente.append(lo_que_siente())
        obedecer(orden)
    return {"foto": np.array(fotos), "siente": np.array(siente, np.float32), "orden": ordenes}, vale(*como_ha_quedado())

def muchas_demos(cuantas, semilla, ve_mal=0.0, prisa=(1.0, 1.0), vuelve=False, ya=()):
    """El programa hace demostraciones hasta juntar tantas buenas. `ve_mal`: cuántos milímetros se equivoca al ver la pieza. Devuelve cuatro tablas: foto, siente, orden y demo."""
    azar, buenas = np.random.default_rng(semilla), list(ya)
    while len(buenas) < cuantas:
        sitio = ZONA + azar.uniform([-80, -100], [80, 100])
        cree = sitio + azar.normal(0, ve_mal, 2)
        demo, bien = grabar(experto(*cree, prisa=azar.uniform(*prisa), vuelve=vuelve), *sitio)
        buenas += [demo] if bien else []
    return *(np.concatenate([demo[nombre] for demo in buenas]) for nombre in ["foto", "siente", "orden"]), np.repeat(np.arange(len(buenas)), [len(demo["orden"]) for demo in buenas])

def leer_demos():
    """Las tablas de P10.1: foto, siente, orden y demo. Si no encuentra el archivo, las rehace con los trazos de ejemplo."""
    archivo = carpeta_de_datos() / "demostraciones.npz"
    if archivo.exists():
        abierto = np.load(archivo)
        print("Abiertas las", abierto["demo"].max() + 1, "demostraciones de P10.1")
        return abierto["foto"], abierto["siente"], abierto["orden"], abierto["demo"]
    print("No encuentro el archivo de P10.1. Lo rehago con los trazos de ejemplo: un minuto...")
    sitios, trazos = ZONA + np.random.default_rng(101).uniform([-80, -100], [80, 100], (5, 2)), leer_trazos(EJEMPLO)
    ya = [grabar(con_alto_y_cierre(np.column_stack([ARRIBA - trazo[:, 1] / ESCALA, IZQUIERDA - trazo[:, 0] / ESCALA]), trazo[:, 2]), *sitio) for trazo, sitio in zip(trazos, sitios)]
    return muchas_demos(50, 10, ve_mal=8, prisa=(0.9, 1.3), ya=[demo for demo, bien in ya if bien])
'''

# ------------------------------------------------------------------ La copia de P10.2, resuelta: resumir la foto, la red, estudiar y examinar (desde 10.3). Detrás de DEMOS
COPIA = '''
# --- Lo que escribiste en P10.2: resumir la foto en tres números, la red que copia, y los tramos de la tarea ---
def lo_azul(foto):
    """Dónde está lo azul en la foto, y cuánto ocupa: columna, fila y número de píxeles."""
    rojo, verde, azul = (foto[:, :, color].astype(int) for color in range(3))
    filas, columnas = np.nonzero((azul > 90) & (rojo * 2 < azul) & (verde * 2 < azul))
    return [columnas.mean(), filas.mean(), len(filas)] if len(filas) else [32, 0, 0]

def lo_que_sabe():
    """Los siete números que entran en la red: tres de ver y cuatro de sentir."""
    return np.concatenate([lo_azul(lo_que_ve()), lo_que_siente()])

CENTRO, ANCHO = np.array([32, 16, 60, 500, 0, 105, 0.4]), np.array([12, 10, 25, 150, 300, 40, 0.4])       # para que todos los números anden cerca del 0 y del 1

def red_nueva(semilla):
    torch.manual_seed(semilla)
    return nn.Sequential(nn.Linear(7, 96), nn.ReLU(), nn.Linear(96, 96), nn.ReLU(), nn.Linear(96, 4))

def estudiar(red, sabe, orden, semilla, vueltas=200, lote=64, tiembla=0.0):
    """Repasa todas las preguntas `vueltas` veces, de 64 en 64. `tiembla`: el truco de C10.2, mover un poco lo que entra."""
    entra = torch.tensor((sabe - CENTRO) / ANCHO, dtype=torch.float32)
    quiere = torch.tensor((orden - CENTRO[3:]) / ANCHO[3:], dtype=torch.float32)
    baraja, lotes = torch.Generator().manual_seed(semilla), len(entra) // lote
    ajusta = torch.optim.Adam(red.parameters(), lr=0.002)
    calma = torch.optim.lr_scheduler.CosineAnnealingLR(ajusta, vueltas * lotes)
    for vuelta in range(vueltas):
        for cuales in torch.randperm(len(entra), generator=baraja)[:lotes * lote].reshape(lotes, lote):
            temblor = tiembla * torch.randn(lote, 7, generator=baraja) if tiembla else 0
            fallo = ((red(entra[cuales] + temblor) - quiere[cuales]) ** 2).mean()
            ajusta.zero_grad()
            fallo.backward()
            ajusta.step()
            calma.step()
    return red

def decidir(red, sabe):
    """La orden que da la red, sabiendo eso."""
    with torch.no_grad():
        orden = red(torch.tensor((sabe - CENTRO) / ANCHO, dtype=torch.float32)).numpy() * ANCHO[3:] + CENTRO[3:]
    return np.clip(orden, [0, -700, 80, 0], [900, 700, 220, 1])

TRAMOS = ["coger", "llevar", "dejar", "volver"]

def siguiente_tramo(tramo):
    """¿Ha acabado ya el tramo que tocaba? Devuelve cuántos lleva hechos: 1 coger, 2 llevar, 3 dejar, 4 volver."""
    (x, y, alto), inclinada = la_pieza(0)
    siento, a_la_marca = lo_que_siente(), np.hypot(x - DEJAR[0], y - DEJAR[1])
    if tramo == 0 and alto > 75 and inclinada < 30:
        return 1
    if tramo == 1 and alto > 75 and a_la_marca < 40:
        return 2
    if tramo == 2 and alto < 62 and a_la_marca < BIEN_DEJADA and inclinada < 5 and siento[3] < 0.2:
        return 3
    if tramo == 3 and np.linalg.norm(siento[:3] - INICIO[:3]) < 25:
        return 4
    return tramo

def sitios_nuevos(cuantos, semilla):
    return ZONA + np.random.default_rng(semilla).uniform([-80, -100], [80, 100], (cuantos, 2))
'''

# ------------------------------------------------------------------ PyTorch, para la red (desde 10.2). Va el último, porque acaba con «Taller listo»
ANTORCHA = '''
# --- PyTorch, para la red ---
try:
    import torch
except ModuleNotFoundError:
    !{sys.executable} -m pip install -q --disable-pip-version-check torch --index-url https://download.pytorch.org/whl/cpu
    import torch
from torch import nn
torch.set_num_threads(1)
print("Taller listo.")
'''

# ------------------------------------------------------------------ El arranque de los cuadernos de ciencia sin mano (desde C10.2). Va el primero, sin TALLER
ARRANQUE = '''
#@title 1. Preparar el taller  { display-mode: "form" }
import matplotlib.pyplot as plt
import numpy as np

AZUL, ROJO, GRIS, VERDE = "#2a78d6", "#d32020", "#87929c", "#2e8b57"

def con_coma(numero, decimales=1):
    texto = f"{numero:.{decimales}f}"
    if float(texto) == 0:
        texto = f"{0:.{decimales}f}"
    return texto.replace(".", ",")
'''

# ------------------------------------------------------------------ El coche que copia, para los cuadernos de ciencia (desde C10.2). COCHE va el último
COCHE = '''
# --- La carretera: en cada instante gira un poco, a un lado o al otro ---
def carretera(pasos, semilla):
    """Cuánto gira la carretera en cada instante. Curvas suaves, a los dos lados."""
    donde = np.arange(pasos) / 12
    corre = np.random.default_rng(semilla).uniform(0, 6)
    return 0.3 * np.sin(donde + corre) + 0.2 * np.sin(2.3 * donde + 2 * corre)

def aprende(curva, desvio, volante):
    """Los dos números que mejor copian al maestro: cuánto caso hacer a la curva, y cuánto al desvío (mínimos cuadrados, P3.3)."""
    return np.linalg.lstsq(np.column_stack([curva, desvio]), volante, rcond=None)[0]

print("Taller listo.")
'''
