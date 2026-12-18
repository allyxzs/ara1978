# Trilingual page (EN default, PT/ES selector, localStorage).
PAGE = r'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Tropical Fruit Atlas · ara1978</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",sans-serif;background:radial-gradient(900px 500px at 85% -10%,#22d3ee33,transparent),#0b0f17;color:#e8edf5;min-height:100vh}
header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between;padding:22px clamp(16px,4vw,44px) 6px}
h1{font-size:clamp(26px,4.4vw,42px);margin:0;letter-spacing:-.02em}h1 .num{color:#22d3ee}
.sub{color:#9fb0c7;margin:6px 0 0;font-size:clamp(14px,2vw,17px)}
.langs{display:flex;gap:6px;background:#141d2d;border:1px solid #26344c;border-radius:999px;padding:5px}
.langs button{border:0;background:transparent;color:#9fb0c7;padding:7px 15px;border-radius:999px;cursor:pointer;font-weight:700}
.langs button.on{background:#22d3ee;color:#0b0f17}
main{padding:18px clamp(16px,4vw,44px) 34px;max-width:1180px;margin:0 auto}
.card{background:linear-gradient(160deg,#16202f,#101826);border:1px solid #26344c;border-radius:22px;padding:22px;box-shadow:0 18px 44px #0008;backdrop-filter:blur(6px)}
.hero{text-align:center}.hero svg{max-width:100%;height:auto}.hero p{color:#22d3ee;font-weight:700;margin:8px 0 0}
.form{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:4px}
label{display:flex;flex-direction:column;gap:7px;font-size:13px;font-weight:700;color:#9fb0c7;text-transform:uppercase;letter-spacing:.06em}
input,select{background:#0d1420;border:1px solid #2b3c58;color:#e8edf5;border-radius:13px;padding:12px 13px;font-size:16px;width:100%}
.actions{display:flex;flex-wrap:wrap;gap:11px;margin-top:18px}
button.go{background:#22d3ee;color:#0b0f17;border:0;border-radius:999px;padding:13px 26px;font-size:16px;font-weight:800;cursor:pointer}
button.ghost{background:transparent;color:#22d3ee;border:1.5px solid #22d3ee;border-radius:999px;padding:12px 22px;font-size:15px;font-weight:700;cursor:pointer}
.note{margin-top:16px;background:#22d3ee14;border:1px solid #22d3ee55;border-radius:14px;padding:12px 15px;color:#d7e1ef;font-size:14px;text-align:left}
.danger{margin-top:16px;background:#3a1414;border:2px solid #f87171;border-radius:14px;padding:14px 16px;color:#fecaca;font-size:15px;font-weight:700;text-align:left}
h2{margin:0 0 14px;font-size:20px}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(158px,1fr));gap:12px}
.stat{background:#0d1420;border:1px solid #26344c;border-radius:16px;padding:14px}.stat b{display:block;font-size:24px;color:#22d3ee;word-break:break-word}
.stat span{font-size:12px;color:#9fb0c7;text-transform:uppercase;letter-spacing:.06em;font-weight:700}
.warn{grid-column:1/-1;background:#2a1a12;border:1px solid #b4530955;border-radius:14px;padding:12px 15px;color:#fcd9b8}
footer{padding:0 clamp(16px,4vw,44px) 26px;color:#7286a0;font-size:13px;text-align:center}
.wrap{display:grid;grid-template-columns:1fr;gap:18px}.hero svg{width:min(560px,100%);height:auto}.form{grid-template-columns:repeat(auto-fit,minmax(170px,1fr))}body{background:radial-gradient(800px 500px at 50% -10%,#22d3ee2b,transparent),#081014}
</style></head><body>
<header><div><h1><span class="num">ara1978</span> <span id="t-title"></span></h1><p class="sub" id="t-subtitle"></p></div>
<nav class="langs" aria-label="Language"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<main><div class="wrap">
<section class="card hero"><svg viewBox="0 0 340 220" width="340" height="220" role="img" aria-label="tropical fruit market stall"><rect x="0" y="14" width="34" height="34" fill="#22d3ee"/><rect x="34" y="14" width="34" height="34" fill="#0e7490"/><rect x="68" y="14" width="34" height="34" fill="#22d3ee"/><rect x="102" y="14" width="34" height="34" fill="#0e7490"/><rect x="136" y="14" width="34" height="34" fill="#22d3ee"/><rect x="170" y="14" width="34" height="34" fill="#0e7490"/><rect x="204" y="14" width="34" height="34" fill="#22d3ee"/><rect x="238" y="14" width="34" height="34" fill="#0e7490"/><rect x="272" y="14" width="34" height="34" fill="#22d3ee"/><rect x="306" y="14" width="34" height="34" fill="#0e7490"/><path d="M0 48 a17 12 0 0 0 34 0 z" fill="#22d3ee"/><path d="M34 48 a17 12 0 0 0 34 0 z" fill="#0e7490"/><path d="M68 48 a17 12 0 0 0 34 0 z" fill="#22d3ee"/><path d="M102 48 a17 12 0 0 0 34 0 z" fill="#0e7490"/><path d="M136 48 a17 12 0 0 0 34 0 z" fill="#22d3ee"/><path d="M170 48 a17 12 0 0 0 34 0 z" fill="#0e7490"/><path d="M204 48 a17 12 0 0 0 34 0 z" fill="#22d3ee"/><path d="M238 48 a17 12 0 0 0 34 0 z" fill="#0e7490"/><path d="M272 48 a17 12 0 0 0 34 0 z" fill="#22d3ee"/><path d="M306 48 a17 12 0 0 0 34 0 z" fill="#0e7490"/><rect x="26" y="84" width="88" height="50" rx="8" fill="#1b2637" stroke="#3a4a63" stroke-width="3"/><circle cx="52" cy="108" r="13" fill="#f59e0b"/><circle cx="78" cy="102" r="11" fill="#f59e0b" opacity="0.75"/><circle cx="92" cy="116" r="10" fill="#f59e0b" opacity="0.55"/><path d="M52 95 q4-9 12-10" stroke="#4ade80" stroke-width="3" fill="none" stroke-linecap="round"/><rect x="128" y="84" width="88" height="50" rx="8" fill="#1b2637" stroke="#3a4a63" stroke-width="3"/><circle cx="154" cy="108" r="13" fill="#22d3ee"/><circle cx="180" cy="102" r="11" fill="#22d3ee" opacity="0.75"/><circle cx="194" cy="116" r="10" fill="#22d3ee" opacity="0.55"/><path d="M154 95 q4-9 12-10" stroke="#4ade80" stroke-width="3" fill="none" stroke-linecap="round"/><rect x="230" y="84" width="88" height="50" rx="8" fill="#1b2637" stroke="#3a4a63" stroke-width="3"/><circle cx="256" cy="108" r="13" fill="#f472b6"/><circle cx="282" cy="102" r="11" fill="#f472b6" opacity="0.75"/><circle cx="296" cy="116" r="10" fill="#f472b6" opacity="0.55"/><path d="M256 95 q4-9 12-10" stroke="#4ade80" stroke-width="3" fill="none" stroke-linecap="round"/><rect x="26" y="146" width="88" height="50" rx="8" fill="#1b2637" stroke="#3a4a63" stroke-width="3"/><circle cx="52" cy="170" r="13" fill="#a3e635"/><circle cx="78" cy="164" r="11" fill="#a3e635" opacity="0.75"/><circle cx="92" cy="178" r="10" fill="#a3e635" opacity="0.55"/><path d="M52 157 q4-9 12-10" stroke="#4ade80" stroke-width="3" fill="none" stroke-linecap="round"/><rect x="128" y="146" width="88" height="50" rx="8" fill="#1b2637" stroke="#3a4a63" stroke-width="3"/><circle cx="154" cy="170" r="13" fill="#facc15"/><circle cx="180" cy="164" r="11" fill="#facc15" opacity="0.75"/><circle cx="194" cy="178" r="10" fill="#facc15" opacity="0.55"/><path d="M154 157 q4-9 12-10" stroke="#4ade80" stroke-width="3" fill="none" stroke-linecap="round"/><rect x="230" y="146" width="88" height="50" rx="8" fill="#1b2637" stroke="#3a4a63" stroke-width="3"/><circle cx="256" cy="170" r="13" fill="#fb923c"/><circle cx="282" cy="164" r="11" fill="#fb923c" opacity="0.75"/><circle cx="296" cy="178" r="10" fill="#fb923c" opacity="0.55"/><path d="M256 157 q4-9 12-10" stroke="#4ade80" stroke-width="3" fill="none" stroke-linecap="round"/></svg><p id="t-hero"></p><div class="note" id="t-note"></div></section>
<section class="card"><form class="form" id="form"></form>
<div class="actions"><button class="go" id="run"></button><button class="ghost" id="demo"></button></div></section>
</div>
<section class="card" style="margin-top:22px"><h2 id="t-result"></h2><div class="grid" id="out"></div></section>
</main><footer id="t-footer"></footer>
<script>
var I18N={"en": {"title": "Tropical Fruit Atlas", "subtitle": "Ripeness windows and preparation, fruit by fruit", "hero": "The market stall: striped awning, six crates of fruit", "note": "Ripeness timing is an estimate — judge by smell, give and colour too. Starfruit is dangerous with kidney disease; discard mouldy fruit.", "run": "Check fruit", "demo": "Load demo", "result": "Atlas entry", "footer": "Local and private · 127.0.0.1 only · zero dependencies", "f_fruit": "Fruit", "f_ripeness": "Ripeness (1 hard - 5 very ripe)", "f_count": "Count", "f_storage": "Storage", "opt_mango": "Mango", "opt_pineapple": "Pineapple", "opt_papaya": "Papaya", "opt_banana": "Banana", "opt_passion_fruit": "Passion fruit", "opt_dragon_fruit": "Dragon fruit", "opt_lychee": "Lychee", "opt_coconut": "Coconut", "opt_guava": "Guava", "opt_starfruit": "Starfruit", "opt_jackfruit": "Jackfruit", "opt_durian": "Durian", "opt_counter": "Counter", "opt_fridge": "Fridge", "r_fruit": "Fruit", "r_ripeness_status": "Ripeness", "r_days_to_ready": "Days to ready", "r_keep_days": "Keeps once ripe (days)", "r_edible_g": "Edible (g)", "r_prep": "Preparation", "r_warnings": "Warnings", "v_hard_unripe": "Hard, unripe", "v_firm": "Firm, ripening", "v_almost_ready": "Almost ready", "v_ready": "Ready to eat", "v_very_ripe": "Very ripe - use today", "v_prep_mango": "Slice cheeks off the flat stone, score and scoop; do not eat skin.", "v_prep_pineapple": "Twist off crown, peel, remove eyes, cut out the woody core.", "v_prep_papaya": "Halve lengthwise, scoop out seeds, peel or scoop the flesh.", "v_prep_banana": "Peel; freeze overripe bananas peeled for baking and smoothies.", "v_prep_passion_fruit": "Halve and scoop pulp and seeds; wrinkled skin means ripe and sweet.", "v_prep_dragon_fruit": "Halve and scoop, or peel like a banana; chill before serving.", "v_prep_lychee": "Crack the brittle shell, remove the glossy seed; eat fresh and cold.", "v_prep_coconut": "Drain the water, crack the shell, lever out flesh; mind sharp tools.", "v_prep_guava": "Wash and eat whole or slice; seeds are edible but hard.", "v_prep_starfruit": "Wash, trim rib edges, slice into stars; remove seeds.", "v_prep_jackfruit": "Oil knife and hands against latex; pull out bulbs, remove seeds.", "v_prep_durian": "Open along seams with gloves; eat custard pods fresh, outdoors if needed.", "w_chill_injury": "Fridge before ripe causes chill injury in this fruit - ripen on the counter first.", "w_overripe": "Very ripe - eat or freeze today; discard if mouldy or fermented-smelling.", "w_starfruit_kidney": "Starfruit can be dangerous with kidney disease and interacts with some medicines - avoid then.", "w_pineapple_mouth": "Pineapple bromelain can sting the mouth; salt water rinse or cooking tames it.", "w_mango_sap": "Mango skin sap irritates some people - peel carefully, wash hands and lips.", "w_durian_smell": "Durian smell is famously strong - store sealed, away from other foods.", "w_ethylene": "Bananas release ethylene - keep away from fruit you do not want to ripen fast.", "w_coconut_tools": "Opening coconuts takes force and sharp tools - work stable and slow."}, "pt": {"title": "Tropical Fruit Atlas", "subtitle": "Janelas de maturação e preparo, fruta por fruta", "hero": "A banca do mercado: toldo listrado, seis engradados de fruta", "note": "O tempo de maturação é estimativa — julgue também por cheiro, maciez e cor. Carambola é perigosa com doença renal; descarte fruta mofada.", "run": "Conferir fruta", "demo": "Carregar demo", "result": "Verbete do atlas", "footer": "Local e privado · só 127.0.0.1 · zero dependências", "f_fruit": "Fruta", "f_ripeness": "Maturação (1 dura – 5 muito madura)", "f_count": "Quantidade", "f_storage": "Armazenamento", "opt_mango": "Manga", "opt_pineapple": "Abacaxi", "opt_papaya": "Mamão", "opt_banana": "Banana", "opt_passion_fruit": "Maracujá", "opt_dragon_fruit": "Pitaya", "opt_lychee": "Lichia", "opt_coconut": "Coco", "opt_guava": "Goiaba", "opt_starfruit": "Carambola", "opt_jackfruit": "Jaca", "opt_durian": "Durian", "opt_counter": "Bancada", "opt_fridge": "Geladeira", "r_fruit": "Fruta", "r_ripeness_status": "Maturação", "r_days_to_ready": "Dias até pronta", "r_keep_days": "Dura madura (dias)", "r_edible_g": "Comestível (g)", "r_prep": "Preparo", "r_warnings": "Alertas", "v_hard_unripe": "Dura, verde", "v_firm": "Firme, amadurecendo", "v_almost_ready": "Quase pronta", "v_ready": "Pronta para comer", "v_very_ripe": "Muito madura - use hoje", "v_prep_mango": "Corte as bochechas do caroço achatado, quadricule e retire com colher; não coma a casca.", "v_prep_pineapple": "Gire a coroa, descasque, retire os olhos e o miolo lenhoso.", "v_prep_papaya": "Corte ao meio no comprimento, retire as sementes, descasque ou retire com colher.", "v_prep_banana": "Descasque; congele bananas muito maduras descascadas para bolos e vitaminas.", "v_prep_passion_fruit": "Corte ao meio e retire polpa e sementes; casca enrugada indica maduro e doce.", "v_prep_dragon_fruit": "Corte ao meio e retire com colher, ou descasque como banana; gele antes de servir.", "v_prep_lychee": "Quebre a casca quebradiça, retire a semente brilhante; coma fresca e gelada.", "v_prep_coconut": "Escorra a água, quebre a casca e solte a polpa; cuidado com ferramentas afiadas.", "v_prep_guava": "Lave e coma inteira ou fatiada; as sementes são comestíveis, mas duras.", "v_prep_starfruit": "Lave, apare as bordas das nervuras, fatie em estrelas; retire as sementes.", "v_prep_jackfruit": "Unte faca e mãos contra o látex; retire os bagos e as sementes.", "v_prep_durian": "Abra pelas costuras com luvas; coma os gomos cremosos frescos, ao ar livre se preciso.", "w_chill_injury": "Geladeira antes de madura causa dano por frio nesta fruta - amadureça na bancada primeiro.", "w_overripe": "Muito madura - coma ou congele hoje; descarte se mofada ou com cheiro fermentado.", "w_starfruit_kidney": "Carambola pode ser perigosa com doença renal e interage com alguns remédios - evite então.", "w_pineapple_mouth": "A bromelina do abacaxi pode arder a boca; água com sal ou cozimento ameniza.", "w_mango_sap": "A seiva da casca da manga irrita algumas pessoas - descasque com cuidado, lave mãos e lábios.", "w_durian_smell": "O cheiro do durian é famosamente forte - guarde fechado, longe de outros alimentos.", "w_ethylene": "Bananas liberam etileno - mantenha longe de frutas que não quer amadurecer rápido.", "w_coconut_tools": "Abrir coco exige força e ferramentas afiadas - trabalhe firme e devagar."}, "es": {"title": "Tropical Fruit Atlas", "subtitle": "Ventanas de maduración y preparación, fruta por fruta", "hero": "El puesto del mercado: toldo a rayas, seis cajas de fruta", "note": "El tiempo de maduración es una estimación — juzga también por olor, tacto y color. La carambola es peligrosa con enfermedad renal; desecha fruta con moho.", "run": "Comprobar fruta", "demo": "Cargar demo", "result": "Entrada del atlas", "footer": "Local y privado · solo 127.0.0.1 · cero dependencias", "f_fruit": "Fruta", "f_ripeness": "Maduración (1 dura – 5 muy madura)", "f_count": "Cantidad", "f_storage": "Almacenamiento", "opt_mango": "Mango", "opt_pineapple": "Piña", "opt_papaya": "Papaya", "opt_banana": "Banana", "opt_passion_fruit": "Maracuyá", "opt_dragon_fruit": "Pitaya", "opt_lychee": "Lichi", "opt_coconut": "Coco", "opt_guava": "Guayaba", "opt_starfruit": "Carambola", "opt_jackfruit": "Yaca", "opt_durian": "Durián", "opt_counter": "Encimera", "opt_fridge": "Nevera", "r_fruit": "Fruta", "r_ripeness_status": "Maduración", "r_days_to_ready": "Días hasta lista", "r_keep_days": "Dura madura (días)", "r_edible_g": "Comestible (g)", "r_prep": "Preparación", "r_warnings": "Avisos", "v_hard_unripe": "Dura, verde", "v_firm": "Firme, madurando", "v_almost_ready": "Casi lista", "v_ready": "Lista para comer", "v_very_ripe": "Muy madura - úsala hoy", "v_prep_mango": "Corta las mejillas del hueso plano, marca en cuadrícula y saca con cuchara; no comas la piel.", "v_prep_pineapple": "Gira la corona, pela, quita los ojos y el corazón leñoso.", "v_prep_papaya": "Parte a lo largo, saca las semillas, pela o saca la pulpa con cuchara.", "v_prep_banana": "Pela; congela bananas muy maduras peladas para hornear y batidos.", "v_prep_passion_fruit": "Parte por la mitad y saca pulpa y semillas; piel arrugada significa maduro y dulce.", "v_prep_dragon_fruit": "Parte por la mitad y saca con cuchara, o pela como banana; enfría antes de servir.", "v_prep_lychee": "Rompe la cáscara quebradiza, quita la semilla brillante; come fresco y frío.", "v_prep_coconut": "Escurre el agua, rompe la cáscara y suelta la pulpa; cuidado con herramientas afiladas.", "v_prep_guava": "Lava y come entera o en rodajas; las semillas son comestibles pero duras.", "v_prep_starfruit": "Lava, recorta los bordes de las costillas, corta en estrellas; quita las semillas.", "v_prep_jackfruit": "Aceita cuchillo y manos contra el látex; saca los bulbos y quita las semillas.", "v_prep_durian": "Abre por las costuras con guantes; come los gajos cremosos frescos, al aire libre si hace falta.", "w_chill_injury": "La nevera antes de madurar causa daño por frío en esta fruta - madura primero en la encimera.", "w_overripe": "Muy madura - come o congela hoy; desecha si tiene moho u olor fermentado.", "w_starfruit_kidney": "La carambola puede ser peligrosa con enfermedad renal e interactúa con algunos medicamentos - evítala entonces.", "w_pineapple_mouth": "La bromelina de la piña puede picar en la boca; agua con sal o cocción lo suaviza.", "w_mango_sap": "La savia de la piel del mango irrita a algunas personas - pela con cuidado, lava manos y labios.", "w_durian_smell": "El olor del durián es famosamente fuerte - guarda cerrado, lejos de otros alimentos.", "w_ethylene": "Las bananas liberan etileno - mantén lejos de fruta que no quieras madurar rápido.", "w_coconut_tools": "Abrir cocos requiere fuerza y herramientas afiladas - trabaja firme y despacio."}};
var FIELDS=[{"id": "fruit", "type": "select", "options": ["mango", "pineapple", "papaya", "banana", "passion_fruit", "dragon_fruit", "lychee", "coconut", "guava", "starfruit", "jackfruit", "durian"], "default": "mango"}, {"id": "ripeness", "type": "number", "options": null, "default": 3}, {"id": "count", "type": "number", "options": null, "default": 4}, {"id": "storage", "type": "select", "options": ["counter", "fridge"], "default": "counter"}];
var lang=localStorage.getItem("ara1978-lang")||"en";
if(!I18N[lang])lang="en";
function t(k){return I18N[lang][k]||k;}
function buildForm(){
  var f=document.getElementById("form");f.innerHTML="";
  FIELDS.forEach(function(fd){
    var lab=document.createElement("label");lab.textContent=t("f_"+fd.id);
    var inp;
    if(fd.type==="select"){inp=document.createElement("select");
      fd.options.forEach(function(o){var op=document.createElement("option");op.value=o;op.textContent=t("opt_"+o);inp.appendChild(op);});
    }else{inp=document.createElement("input");inp.type="number";inp.step="any";}
    inp.id="in-"+fd.id;inp.value=fd.default;lab.appendChild(inp);f.appendChild(lab);
  });
}
function applyLang(){
  document.documentElement.lang=lang==="pt"?"pt-BR":lang;
  ["title","subtitle","hero","note","result","footer"].forEach(function(k){
    document.getElementById("t-"+k).textContent=t(k);});
  document.getElementById("run").textContent=t("run");
  document.getElementById("demo").textContent=t("demo");
  document.querySelectorAll(".langs button").forEach(function(b){
    b.classList.toggle("on",b.dataset.lang===lang);});
  var vals={};FIELDS.forEach(function(fd){var el=document.getElementById("in-"+fd.id);if(el)vals[fd.id]=el.value;});
  buildForm();
  FIELDS.forEach(function(fd){if(vals[fd.id]!==undefined)document.getElementById("in-"+fd.id).value=vals[fd.id];});
}
function fmt(v){
  if(Array.isArray(v))return v.map(function(x){return t("w_"+x)!==("w_"+x)?t("w_"+x):x;}).join(" ");
  if(v&&typeof v==="object")return Object.keys(v).map(function(k){return k.replace(/_/g," ")+": "+v[k];}).join(" · ");
  if(typeof v==="string"&&t("v_"+v)!==("v_"+v))return t("v_"+v);
  return String(v);
}
function render(data){
  var out=document.getElementById("out");out.innerHTML="";
  if(data.error){var e=document.createElement("div");e.className="warn";e.textContent=data.error;out.appendChild(e);return;}
  Object.keys(data).forEach(function(k){
    if(k==="warnings"&&(!data[k]||!data[k].length))return;
    var d=document.createElement("div");
    if(k==="warnings"){d.className="warn";d.textContent=t("r_warnings")+": "+fmt(data[k]);}
    else{d.className="stat";var b=document.createElement("b");b.textContent=fmt(data[k]);
      var s=document.createElement("span");s.textContent=t("r_"+k)!==("r_"+k)?t("r_"+k):k.replace(/_/g," ");
      d.appendChild(b);d.appendChild(s);}
    out.appendChild(d);
  });
}
function payload(){
  var p={};FIELDS.forEach(function(fd){var v=document.getElementById("in-"+fd.id).value;
    p[fd.id]=fd.type==="select"?v:Number(v);});return p;
}
document.getElementById("run").addEventListener("click",function(){
  fetch("/api/atlas",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(payload())})
    .then(function(r){return r.json();}).then(render);
});
document.getElementById("demo").addEventListener("click",function(){
  fetch("/api/demo").then(function(r){return r.json();}).then(render);
});
document.querySelectorAll(".langs button").forEach(function(b){
  b.addEventListener("click",function(){lang=b.dataset.lang;
    localStorage.setItem("ara1978-lang",lang);applyLang();});
});
applyLang();
fetch("/api/demo").then(function(r){return r.json();}).then(render);
</script></body></html>
'''
