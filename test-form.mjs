import {readFile} from 'node:fs/promises';
import assert from 'node:assert/strict';
const src=await readFile('functions/api/enquiry.js','utf8');
const {onRequestPost} = await import('data:text/javascript;base64,'+Buffer.from(src).toString('base64'));
const origin='https://boltonbathroomfitters.uk', env={WEB3FORMS_ACCESS_KEY:'mock'};
let submissions=0,mode='ok';
globalThis.fetch=async (url,params)=>{
  submissions++;
  const b=JSON.parse(params.body);
  assert.equal(url,'https://api.web3forms.com/submit');
  assert.equal(b.access_key,'mock');
  assert.equal(b.name,'Example Test');
  assert.equal(b.service,'Walk-in showers');
  assert(!('untrusted' in b));
  if(mode==='timeout')throw Error('test timeout');
  return Response.json({success:mode==='ok'},{status:mode==='reject'?403:200});
};
const data={name:'Example Test',phone:'07700 900000',service:'Walk-in showers',area:'Bolton',message:'Test only',website:'',untrusted:'ignore'};
async function test(code,changes={},host=origin,headers={},conf=env){
  const request=new Request(host+'/api/enquiry',{method:'POST',headers:{Origin:host,'Content-Type':'application/json',...headers},body:JSON.stringify({...data,...changes})});
  const result=await onRequestPost({request,env:conf});
  assert.equal(result.status,code);
  assert.equal((await result.json()).success,code===200);
}
await test(403,{},'https://preview.example.org');await test(403,{},origin,{Origin:'https://example.org'});
await test(415,{},origin,{'Content-Type':'text/plain'});await test(503,{},origin,{},{});await test(413,{message:'a'.repeat(8500)});
for(const field of [{name:''},{area:''},{service:'Other'},{website:'spam'},{phone:'1234'},{message:'a'.repeat(1201)}])await test(400,field);
assert.equal(submissions,0);
await test(200);for(mode of ['reject','error','timeout'])await test(502);
assert.equal(submissions,4);
console.log('15 offline form tests passed. No external requests.');
