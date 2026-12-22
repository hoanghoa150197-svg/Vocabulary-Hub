// Public projection: never spread private records into output.
const str=v=>typeof v==='string'?v:'';
const live=x=>x&&!x.deleted;
const sorted=a=>a.slice().sort((x,y)=>(x.sortOrder||0)-(y.sortOrder||0));
export function project(d,lessonId,mode='both') {
 const l=d.lessons.find(x=>x.id===lessonId&&live(x)); if(!l) return null;
 const [repo,lang]=l.key.split('|'); const language=lang==='zh'?'zh':lang;
 const adapter=repo==='vocab'?'word-'+(lang==='zh'?'cn':'en'):repo==='sentence'?'sentence':repo==='shadow'?'shadow-'+(lang==='zh'?'cn':'en'):'memory-metro';
 if(!['vocab|en','vocab|zh','sentence|en','sentence|zh','shadow|en','shadow|zh','memory|en','memory|zh','memory|general'].includes(l.key))throw Error('Unsupported repository');
 const items=[],words=[]; const byId=new Map(d.items.filter(live).map(x=>[x.id,x])); const topics=new Map(d.topics.filter(live).map(x=>[x.id,str(x.name)]));
 const examples=(id,cid)=>sorted(d.examples.filter(e=>live(e)&&e.vocabularyId===id&&(e.collocationId||null)===cid)).map(e=>[str(e.text),str(e.phon),str(e.translation)].filter(Boolean).join('\n')).join('\n\n');
 const counts=new Map();
 for(const id of l.items){const x=byId.get(id);if(!x||x.key!==l.key)continue;const n=(counts.get(id)||0)+1;counts.set(id,n);const source_id=n===1?id:id+':occ:'+n;const word=str(x.word),phon=str(x.phon),meaning=str(x.meaning),topic=topics.get(x.topicId)||'Chưa phân loại';
 if(repo==='vocab'){
 const cs=sorted(d.collocations.filter(c=>live(c)&&c.vocabularyId===id));
 const emit=(sid,w,p,m,ex,kind,hv='',pos='')=>{const gloss=[m,pos?`(${pos})`:''].filter(Boolean).join(' ');items.push(lang==='zh'?{source_id:sid,han:w,py:p,hanviet:hv,meaning:m,example:ex,type:pos,topic,kind}:{source_id:sid,word:w,ipa:p,meaning:gloss,example:ex,topic,kind});};
 if(mode==='both'||(mode==='words'&&x.kind!=='collocation')||(mode==='collocations'&&x.kind==='collocation'))emit(source_id,word,phon,meaning,[...cs.map(c=>[str(c.text),str(c.phon),str(c.meaning),examples(id,c.id)].filter(Boolean).join('\n')),examples(id,null),str(x.legacyExample)].filter(Boolean).join('\n\n'),str(x.kind),str(x.hanviet),str(x.partOfSpeech));
 if(mode!=='words')for(const c of cs)emit(source_id+':collocation:'+c.id,str(c.text),str(c.phon),str(c.meaning),examples(id,c.id),'collocation');
 }else if(repo==='sentence'){items.push({source_id,text:word,phon,meaning,topic,custom:str(x.custom)});}
 else if(repo==='shadow'){const pron=lang==='zh'?{pinyin:phon}:{ipa:phon};if(x.tab==='words'){const context=byId.get(x.contextSentenceId);words.push({source_id,word,...pron,meaning,context:context&&context.key===l.key&&l.items.includes(context.id)?str(context.word):str(x.extra)});}else items.push({source_id,en:word,...pron,vi:meaning,grammarNote:str(x.extra),start_ms:Number.isSafeInteger(x.startMs)?x.startMs:null,end_ms:Number.isSafeInteger(x.endMs)?x.endMs:null});}
 else if(lang==='general')items.push({source_id,word,phonetic:'',meaning,example:str(x.extra),info:word,content:meaning,note:str(x.extra),language:'general'});
 else items.push({source_id,word,phonetic:phon,meaning,example:str(x.extra),language,info:word,content:meaning,note:str(x.extra)});
 }
 const result={schema_version:1,adapter_version:1,adapter,repository_type:repo,language,lesson_id:l.id,title:str(l.name),item_count:items.length+words.length,items};
 if(repo==='shadow'){result.videoUrl=/^https:\/\//i.test(str(l.videoUrl))?str(l.videoUrl):'';result.words=words;result.sentences=items;}
 return result;
}
export async function version(payload){const b=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(JSON.stringify(payload)));return Array.from(new Uint8Array(b),x=>x.toString(16).padStart(2,'0')).join('');}
