import {PMTiles} from 'pmtiles';import {VectorTile} from '@mapbox/vector-tile';import Pbf from 'pbf';
const p=new PMTiles('https://overturemaps-extras-us-west-2.s3.us-west-2.amazonaws.com/tiles/2026-12-16.0/buildings.pmtiles'),Z=14,N=2**Z,R=Math.PI/180;
const cache=new Map(),tile=(x,y)=>{const k=x+'/'+y;if(!cache.has(k))cache.set(k,p.getZxy(Z,x,y).then(r=>r?new VectorTile(new Pbf(new Uint8Array(r.data))).layers.building:null).catch(e=>{cache.delete(k);throw e}));return cache.get(k)};
// Prédios num raio em metros. Coordenadas locais: x leste, y sul.
export async function around(la,lo,rad){const X=(lo+180)/360*N,Y=(1-Math.asinh(Math.tan(la*R))/Math.PI)/2*N,m=40075016.7*Math.cos(la*R)/N,q=rad/m,out=new Map(),jobs=[];
for(let x=Math.floor(X-q);x<=Math.floor(X+q);x++)for(let y=Math.floor(Y-q);y<=Math.floor(Y+q);y++)jobs.push(tile(x,y).then(L=>{if(!L)return;const s=m/L.extent,ox=(x-X)*m,oy=(y-Y)*m;for(let i=0;i<L.length;i++){const f=L.feature(i),b=f.bbox();if(b[0]*s+ox>rad||b[2]*s+ox<-rad||b[1]*s+oy>rad||b[3]*s+oy<-rad)continue;const a=f.properties;if(a.is_underground===true)continue;
const rings=f.loadGeometry().map(r=>r.map(c=>[c.x*s+ox,c.y*s+oy])),id=String(a.id||x+'_'+y+'_'+i),n=(b[2]-b[0])*(b[3]-b[1]),o=out.get(id);if(!o||o.n<n)out.set(id,{id,n,rings,h:+a.height||0,f:+a.num_floors||0})}}));
await Promise.all(jobs);return[...out.values()]}
