import {T,m,box,rbox,cyl,sph,G,pos} from './props.js';const sn=Math.sin,PI=Math.PI;
const cap=(r,l,c,x=0,y=0,z=0)=>{const o=new T.Mesh(new T.CapsuleGeometry(r,l,6,16),m(c));o.position.set(x,y,z);o.castShadow=true;return o};
function per({ropa='#e5322d',pan='#2c3e66',piel='#d9a07a',pelo='#2a1a12',est=0,falda,cel=1}={}){const g=new T.Group(),pier=s=>{const q=G(cap(.13,.42,falda?piel:pan,0,-.3),rbox(.24,.16,.4,.07,'#fff',0,-.6,.06));q.position.set(s*.17,.68,0);return q},l1=pier(-1),l2=pier(1);
 const cu=cyl(.24,falda?.52:.34,.85,ropa,0,1.1,0,22);const ho=sph(.25,ropa,0,1.5);ho.scale.set(1.15,.7,.95);const cab=G(sph(.47,piel,0,0),sph(.07,piel,-.47,-.02),sph(.07,piel,.47,-.02));cab.position.y=2.02;
 for(const s of[-1,1]){const o=sph(.062,'#1b1420',s*.16,.02,.44);o.scale.y=1.35;cab.add(o);const ce=box(.15,.035,.03,pelo,s*.16,.17,.45);cab.add(ce);const r=sph(.06,'#f2857c',s*.27,-.12,.385);r.scale.z=.3;cab.add(r)}
 const bo=new T.Mesh(new T.TorusGeometry(.11,.026,8,16,PI),m('#8a2430'));bo.rotation.z=PI;bo.position.set(0,-.1,.445);cab.add(bo);
 const cas=(k=1.1,y=.08,z=-.06)=>{const o=new T.Mesh(new T.SphereGeometry(.47*k,22,14,0,2*PI,0,PI*.5),m(pelo));o.position.set(0,y,z);o.rotation.x=-.25;o.castShadow=true;return o};
 if(est===0)cab.add(cas());if(est===1)cab.add(cas(),sph(.2,pelo,0,.6,-.12));if(est===2){cab.add(cas(1.12));const o=cap(.32,.42,pelo,0,-.22,-.25);cab.add(o)}if(est===3)for(let i=0;i<13;i++){const a=i*2.4;cab.add(sph(.18,pelo,Math.cos(a)*.34,.25+(i%4)*.07,-.08+sn(a)*.3))}if(est===4){cab.add(cas());const b=sph(.34,pelo,0,-.24,.17);b.scale.set(1,.72,.86);cab.add(b);bo.position.z=.475}if(est===5){cab.add(cas(1.14,.06,-.03),box(.5,.06,.4,ropa,0,.2,.52));cab.children.at(-2).material=m(ropa)}
 const br=s=>{const q=G(cap(.105,.4,ropa,0,-.24),sph(.125,piel,0,-.54));q.position.set(s*.36,1.46,0);return q},b1=br(-1),b2=br(1);if(cel){b2.add(box(.22,.4,.05,'#15161c',0,-.66,.12),box(.18,.34,.06,m('#fff','#9fd8ff'),0,-.66,.12))}
 g.add(l1,l2,cu,ho,cab,b1,b2);g.userData={l1,l2,cab,b1,b2};return g}
const pose=(g,{a=.2,b=.2,ab=0,bb=0,walk=0,look=0,tilt=0,y=0}={})=>{const u=g.userData;u.b1.rotation.set(-ab,0,-a);u.b2.rotation.set(-bb,0,b);const s=sn(walk*2*PI)*.6*(walk?1:0);u.l1.rotation.x=s;u.l2.rotation.x=-s;if(walk){u.b1.rotation.x-=s;}u.cab.rotation.set(tilt,look,0);g.position.y=y};
export {cap,per,pose};
