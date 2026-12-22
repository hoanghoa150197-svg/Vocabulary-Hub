import {project,version} from './adapters.mjs';
// Bound actual bytes, including requests without Content-Length.
async function readBounded(req, limit=4096){
 const declared=req.headers.get('content-length');
 if(declared!==null && Number(declared)>limit)return null;
 if(!req.body)return '';
 const reader=req.body.getReader(), decoder=new TextDecoder();let size=0,out='';
 try{for(;;){const {done,value}=await reader.read();if(done)break;size+=value.byteLength;if(size>limit){await reader.cancel();return null;}out+=decoder.decode(value,{stream:true});}return out+decoder.decode();}finally{reader.releaseLock();}
}
export function createHandler(db){
const cors={'Access-Control-Allow-Origin':'*','Access-Control-Allow-Headers':'authorization, apikey, content-type, x-client-info','Access-Control-Allow-Methods':'POST, OPTIONS','Cache-Control':'no-store','Referrer-Policy':'no-referrer'};
const reply=(data,status=200)=>new Response(JSON.stringify(data),{status,headers:{...cors,'Content-Type':'application/json; charset=utf-8'}});
const token=()=>Array.from(crypto.getRandomValues(new Uint8Array(32)),x=>x.toString(16).padStart(2,'0')).join('');
async function snapshot(uid){const {data,error}=await db.from('ecosystem_app_data').select('data').eq('user_id',uid).eq('app_id','vocabulary_hub_v1').maybeSingle();if(error)throw error;const raw=data?.data?.state;return raw?(typeof raw==='string'?JSON.parse(raw):raw):null;}
return async req=>{if(req.method==='OPTIONS')return new Response(null,{headers:cors});if(req.method!=='POST')return reply({error:'Method not allowed'},405);
 try{const text=await readBounded(req);if(text===null)return reply({error:'Request too large'},413);let b;try{b=JSON.parse(text)}catch{return reply({error:'Invalid JSON'},400)}if(!b||typeof b!=='object'||Array.isArray(b))return reply({error:'Invalid request'},400);const action=b.action;if(!['read','version','status','create','rotate','pause','resume','revoke'].includes(action))return reply({error:'Unknown action'},400);
 if(action==='read'||action==='version'){
 if(typeof b.token!=='string'||!/^[a-f0-9]{64}$/.test(b.token))return reply({error:'Invalid link'},400);
 const {data:s,error}=await db.from('vh_share_links').select('owner_id,lesson_id,status,mode').eq('token',b.token).maybeSingle();if(error)throw error;if(!s)return reply({error:'Link not found'},404);if(s.status!=='active')return reply({error:s.status==='paused'?'Link paused':'Link revoked'},s.status==='paused'?403:410);
 const d=await snapshot(s.owner_id);const p=d&&project(d,s.lesson_id,s.mode);if(!p)return reply({error:'Lesson unavailable'},404);const content_version=await version(p);return reply(action==='version'?{schema_version:1,lesson_id:p.lesson_id,content_version}:{...p,content_version});
 }
 const jwt=req.headers.get('Authorization')?.match(/^Bearer (.+)$/i)?.[1];if(!jwt)return reply({error:'Login required'},401);const {data:{user},error:authError}=await db.auth.getUser(jwt);if(authError||!user)return reply({error:'Login required'},401);
 if(typeof b.lesson_id!=='string'||!/^[A-Za-z0-9_-]{1,200}$/.test(b.lesson_id))return reply({error:'Invalid lesson'},400);
 const owner_id=user.id,lesson_id=b.lesson_id;const q=()=>db.from('vh_share_links').select('id,token,status,mode').eq('owner_id',owner_id).eq('lesson_id',lesson_id).in('status',['active','paused']);
 const {data:current,error:e}=await q().maybeSingle();if(e)throw e;
 if(action==='status')return reply({link:current});
 if(action==='create'||action==='rotate'){
 const mode=['both','words','collocations'].includes(b.mode)?b.mode:'both';const d=await snapshot(owner_id);if(!d||!project(d,lesson_id,mode))return reply({error:'Sync lesson first'},409);
 if(action==='create'&&current)return reply({link:current});
 // Atomic rotation via restricted RPC; concurrent creates cannot duplicate a live link.
 const {data,error}=await db.rpc('vh_share_replace',{p_owner:owner_id,p_lesson:lesson_id,p_token:token(),p_mode:mode,p_rotate:action==='rotate'});if(error)throw error;return reply({link:data});
 }
 if(!['pause','resume','revoke'].includes(action))return reply({error:'Unknown action'},400);if(!current)return reply({error:'No link'},404);
 const status=action==='pause'?'paused':action==='resume'?'active':'revoked';const {data,error}=await db.from('vh_share_links').update({status}).eq('id',current.id).eq('owner_id',owner_id).eq('status',current.status).select('id,token,status,mode').maybeSingle();if(error)throw error;if(!data)return reply({error:'Link changed; retry'},409);return reply({link:status==='revoked'?null:data});
 }catch{return reply({error:'Request failed; verify deployment and database'},500)}
};
}
