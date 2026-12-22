// Cloudflare Pages Function. WEB3FORMS_ACCESS_KEY must be configured on production.
const siteHosts = new Set(['boltonbathroomfitters.uk','www.boltonbathroomfitters.uk']);
const reply = (status, success=false) => Response.json({success},{status,headers:{'Cache-Control':'no-store'}});
const services = new Set(['Help me decide','Full bathroom refits','Walk-in showers','Small bathrooms','En-suite bathrooms','Wet rooms','uPVC wall panels']);
export async function onRequestPost({request,env}) {
  const url = new URL(request.url);
  if (!siteHosts.has(url.hostname) || url.protocol!=='https:' || request.headers.get('Origin')!==url.origin) return reply(403);
  if (!request.headers.get('Content-Type')?.toLowerCase().startsWith('application/json')) return reply(415);
  if (Number(request.headers.get('Content-Length'))>8192) return reply(413);
  let input;
  try {
    const raw=await request.text();
    if(raw.length>8192)return reply(413);
    input=JSON.parse(raw);
  } catch {return reply(400)}
  if(!input || input.website || !services.has(input.service))return reply(400);
  const clean=(v)=>typeof v==='string'?v.replace(/[\u0000-\u001f\u007f]/g,' ').trim():'';
  const name=clean(input.name),phone=clean(input.phone),area=clean(input.area),message=clean(input.message);
  if(name.length<2||name.length>80||!area||area.length>80||message.length>1200||phone.length>24||!/^[+()\d .-]+$/.test(phone)||!/^\d{9,15}$/.test(phone.replace(/\D/g,''))) return reply(400);
  if (!env.WEB3FORMS_ACCESS_KEY) return reply(503);
  try {
    const response=await fetch('https://api.web3forms.com/submit',{method:'POST',
      headers:{'Content-Type':'application/json',Accept:'application/json'},
      body:JSON.stringify({access_key:env.WEB3FORMS_ACCESS_KEY,subject:'Bathroom visit request from Bolton Bathroom Fitters',
        from_name:'Bolton Bathroom Fitters',name,phone,area,service:input.service,message}),
      signal:AbortSignal.timeout(14000)});
    return response.ok && (await response.json()).success===true ? reply(200,true):reply(502);
  } catch {return reply(502)}
}
