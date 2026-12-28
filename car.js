import * as T from './vendor/three.js';

const stage = document.querySelector('.car');
const canvas = document.createElement('canvas');
if (canvas.getContext('webgl2', {alpha:true, antialias:true})) initialise();

function initialise() {
  const renderer = new T.WebGLRenderer({canvas, alpha:true, antialias:true});
  const scene = new T.Scene();
  const camera = new T.OrthographicCamera(-3.5,3.5,1.65,-1.65,.1,50);
  const paint = colour => new T.MeshPhongMaterial({color:colour, shininess:55, side:T.DoubleSide});
  const red = paint(0xcf091b), carbon = paint(0x16171b), white = paint(0xececef);
  const rubber = new T.MeshStandardMaterial({color:0x19191b,roughness:.88});
  const steel = paint(0x52545b);
  function mesh(geometry, material, x=0,y=0,z=0) {
    const part = new T.Mesh(geometry,material);
    part.position.set(x,y,z);
    scene.add(part);
    return part;
  }
  function box(mat,x,y,z,l,h,w) {
    return mesh(new T.BoxGeometry(l,h,w),mat,x,y,z);
  }
  function rod(mat,r,...points) {
    const path = new T.CatmullRomCurve3(points.map(p=>new T.Vector3(...p)));
    mesh(new T.TubeGeometry(path,24,r,10),mat);
  }
  // Loft elliptical cross-sections along the chassis centreline.
  function shell(mat,sections) {
    const vertices=[], indices=[];
    sections.forEach(([x,y,width,height],i)=>{
      for(let j=0;j<40;j++){
        const a=j*Math.PI/20;
        vertices.push(x,y+height*Math.cos(a),width*Math.sin(a));
        const k=i*40+j, n=i*40+(j+1)%40;
        if(i) indices.push(k,n,k-40,n,n-40,k-40);
      }
    });
    const geometry=new T.BufferGeometry();
    geometry.setAttribute('position',new T.Float32BufferAttribute(vertices,3));
    geometry.setIndex(indices);
    geometry.computeVertexNormals();
    mesh(geometry,mat);
  }
  box(carbon,.62,.093,0,3.18,.08,1.55);
  shell(red,[[-2.84,.19,0,0],[-2.79,.2,.09,.055],[-2.1,.32,.135,.10],
    [-1.35,.4,.22,.16],[-.8,.41,.29,.24],[0,.37,.36,.27],[1.95,.29,.2,.15],[2.3,.3,0,0]]);
  shell(red,[[-.58,.34,0,0],[-.47,.36,.74,.2],[0,.37,.76,.24],[.65,.34,.63,.22],[1.66,.29,.27,.13]]);
  shell(white,[[.15,.54,0,0],[.4,.65,.18,.31],[.67,.63,.19,.29],[1.8,.45,.075,.12],[2.1,.42,0,0]]);
  mesh(new T.SphereGeometry(1,40,24),carbon,-.13,.62,0).scale.set(.42,.085,.235);
  mesh(new T.SphereGeometry(1,32,24),carbon,.39,.85,0).scale.set(.05,.085,.115);
  rod(carbon,.032,[-.55,.61,0],[-.48,.77,0]);
  for(const s of [-1,1]){
    rod(carbon,.033,[-.48,.77,0],[-.27,.78,.225*s],[.13,.73,.26*s],[.29,.61,.26*s]);
    box(carbon,-.472,.4,.49*s,.045,.18,.35);
    box(red,-.61,.65,.53*s,.12,.07,.17);
    rod(carbon,.012,[-.65,.56,.23*s],[-.61,.63,.53*s]);
    box(carbon,.5,.17,.77*s,2.65,.12,.025);
    box(red,-2.58,.17,.975*s,.52,.23,.04).rotation.z=.13;
    box(carbon,2.34,.74,.5*s,.46,.43,.035);
    box(carbon,2.22,.59,.11*s,.06,.59,.03);
    for(const x of [-1.82,1.87]){
      const w=x<0?.32:.41, z=s*(1-w/2);
      const profile = [[.226,-.5],[.32,-.5],[.35,-.46],[.36,-.36],[.36,.36],[.35,.46],[.32,.5],[.226,.5],[.226,-.5]];
      mesh(new T.LatheGeometry(profile.map(([r,h])=>new T.Vector2(r,h*w)),64),rubber,x,.36,z).rotation.x=Math.PI/2;
      mesh(new T.CylinderGeometry(.23,.23,w,64),carbon,x,.36,z).rotation.x=Math.PI/2;
      for(const [r,t,m] of [[.287,.009,red],[.218,.008,steel],[.08,.009,steel]]){
        mesh(new T.TorusGeometry(r,t,8,72),m,x,.36,s*1.001);
      }
      mesh(new T.CylinderGeometry(.045,.045,.025,12),steel,x,.36,s*1.01).rotation.x=Math.PI/2;
      for(const h of [.23,.43]) for(const dx of [-.36,.48])
        rod(carbon,.024,[x+dx,h,.12*s],[x,.36,.8*s]);
    }
  }
  for(let i=0;i<4;i++) box(i===3?red:carbon,-2.77+i*.13,.098+i*.05,0,.19,.035,1.95).rotation.z=.24;
  box(carbon,2.26,.78,0,.37,.06,1).rotation.z=.22;
  box(red,2.42,.914,0,.21,.065,1.03).rotation.z=.5;
  scene.add(new T.HemisphereLight(0xffffff,0xabaeba,1.6));
  for(const [x,y,z,intensity] of [[-4,6,4,2],[3,4,-4,2.7]]){
    const light=new T.DirectionalLight(0xffffff,intensity);
    light.position.set(x,y,z);
    scene.add(light);
  }
  function draw(angle=-.62){
    camera.position.set(10*Math.sin(angle),4,10*Math.cos(angle));
    camera.lookAt(-.36,.4,0);
    renderer.render(scene,camera);
  }
  new ResizeObserver(()=>{
    const scale=Math.min(devicePixelRatio,2);
    renderer.setSize(stage.clientWidth*scale,stage.clientHeight*scale,false);
    draw();
  }).observe(stage);
  stage.replaceChildren(canvas);
  draw();
  if(!matchMedia('(prefers-reduced-motion: reduce)').matches){
    const hero=stage.closest('.hero');
    hero.onpointermove=e=>draw(-.62+.65*(e.clientX/innerWidth-.5));
    hero.onpointerleave=()=>draw();
  }
}
