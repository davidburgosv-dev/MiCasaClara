// Pruebas de lógica con DOM y almacenamiento simulados; sin dependencias.
const {readFileSync}=require('node:fs');
const vm=require('node:vm');
const assert=require('node:assert/strict');
const html=readFileSync(process.argv[2],'utf8');
const source=html.match(/<script>([\s\S]*?)<\/script>/)[1];
function setup(initial=null){
  const store=new Map(initial===null?[]:[["micasa_clara_v1",initial]]);let downloads=[];
  const nodes=new Map(), events={}, confirmations=[];
  let focused=null, allowLeave=false, failSave=false;
  function element(id){return {id,value:'',textContent:'',dataset:{},setAttribute(){},focus(){focused=this},classList:{toggle(){}}}}
  const main=element('main');
  Object.defineProperty(main,'innerHTML',{set(markup){
    nodes.clear();
    for(const match of markup.matchAll(/id="([^"]+)"/g))nodes.set(match[1],element(match[1]));
    const heading=markup.match(/<h1\b[^>]*>(.*?)<\/h1>/);
    if(heading){const h=element('heading');h.textContent=heading[1];nodes.set('h1',h)}
  }});
  main.querySelector=selector=>nodes.get(selector)||null;
  const document={body:{classList:{remove(){},toggle(){}}},documentElement:{style:{setProperty(){}}},createElement:()=>({click(){downloads.push(this)}}),querySelector:selector=>selector==='nav.footer'?{getBoundingClientRect:()=>({height:80})}:selector==='#main'?main:nodes.get(selector.slice(1))||null,
    querySelectorAll:()=>[],getElementById:id=>nodes.get(id)||null};
  const context=vm.createContext({document,window:{scrollTo(){},addEventListener:(name,fn)=>events[name]=fn},
    localStorage:{getItem:k=>store.get(k)??null,setItem(k,v){if(failSave)throw Error('storage blocked');store.set(k,v)}},innerHeight:844,addEventListener(){},Blob,URL,setTimeout(){},
    confirm:message=>{confirmations.push(message);return allowLeave},console,Date,Math});
  vm.runInContext(source,context);
  return {store,downloads,run:code=>vm.runInContext(code,context),nodes,events,confirmations,
    focus:()=>focused,allow:value=>allowLeave=value,fail:value=>failSave=value};
}

const R=[];const v=process.argv[2].includes('v2')?'V2':'V1';
function test(id,desc,fn){try{fn();R.push({id:v+'-'+id,desc,estado:'APROBADO',detalle:'Aserción ejecutada en DOM/almacenamiento simulados'})}catch(e){R.push({id:v+'-'+id,desc,estado:'FALLIDO',detalle:e.message})}}
const get=t=>JSON.parse(t.store.get('micasa_clara_v1')||'[]');
function seed(t){t.run("start();form.room='Baño';form.title='Grieta QA';form.description='Texto QA';step=4;render()")}
test('01','Validación habitación y foco',()=>{let t=setup();t.run('start()');t.nodes.get('next').onclick();assert.equal(t.run('step'),1);assert.equal(t.focus().id,'error')});
test('02','Validación campos vacíos y foco',()=>{let t=setup();t.run("start();form.room='Baño';step=2;render()");t.nodes.get('next').onclick();assert.equal(t.run('step'),2);assert.equal(t.focus().id,'error')});
test('03','Retroceso guarda lo escrito',()=>{let t=setup();t.run("start();form.room='Baño';step=2;render()");t.nodes.get('title').value='QA';t.nodes.get('description').value='Texto';t.nodes.get('next').onclick();t.nodes.get('prev').onclick();assert.equal(t.run('form.title'),'QA')});
test('04','Guardar y preservar esquema',()=>{let t=setup();seed(t);t.nodes.get('next').onclick();assert.equal(t.run('page'),'success');assert.equal(get(t)[0].title,'Grieta QA');assert.equal(get(t).length,1)});
test('05','Lectura de registro persistido',()=>{let t=setup();seed(t);t.nodes.get('next').onclick();let u=setup(t.store.get('micasa_clara_v1'));assert.equal(u.run('records[0].title'),'Grieta QA')});
test('06','Foto opcional: seleccionar y vaciar evento',()=>{let t=setup();t.run("start();step=3;render()");let n=t.nodes.get('photo');n.files=[{name:'QA.png'}];n.onchange();assert.equal(t.run('form.photoName'),'QA.png');n.files=[];n.onchange();assert.equal(t.run('form.photoName'),'')});
test('07','Cancelar salida protege borrador',()=>{let t=setup();seed(t);t.run("go('help')");assert.equal(t.run('page'),'wizard');assert.equal(t.confirmations.length,1)});
test('08','Fallo escritura conserva formulario',()=>{let t=setup();seed(t);t.fail(true);t.nodes.get('next').onclick();assert.equal(t.run('page'),'wizard');assert.equal(t.run('records.length'),0);assert.equal(t.run('form.title'),'Grieta QA')});
test('09','Cancelar y confirmar eliminación',()=>{let t=setup();seed(t);t.nodes.get('next').onclick();t.run("viewId=records[0].id;go('detail')");t.nodes.get('remove').onclick();assert.equal(get(t).length,1);t.allow(true);t.nodes.get('remove').onclick();assert.equal(get(t).length,0)});
test('10','Exportación genera nombre de archivo',()=>{let t=setup();seed(t);t.nodes.get('next').onclick();t.run("go('records')");t.nodes.get('export').onclick();assert.equal(t.downloads[0].download,'micasa-clara-registros.json')});
test('11','Datos dañados conservados antes de escribir',()=>{let bad='[{"id":"x"},';let t=setup(bad);seed(t);t.nodes.get('next').onclick();assert.ok([...t.store.entries()].some(([k,val])=>k.includes('_respaldo_')&&val===bad),'Dato original no respaldado')});
test('12','Edición conserva id y fecha y no duplica',()=>{let t=setup();seed(t);t.nodes.get('next').onclick();let old=get(t)[0];t.run("startEdit(records[0].id);form.title='Corregido'");t.nodes.get('next').onclick();let r=get(t);assert.equal(r.length,1);assert.equal(r[0].id,old.id);assert.equal(r[0].date,old.date);assert.equal(r[0].title,'Corregido')});
console.log(JSON.stringify(R,null,2));
