const form=document.getElementById('chat-form');
const input=document.getElementById('message-input');
const messages=document.getElementById('messages');
const sendButton=document.getElementById('send-button');
const welcome=document.getElementById('welcome');
const modeLabel=document.getElementById('mode-label');
let conversationId=null;

function addMessage(role,text){
  const item=document.createElement('div');
  item.className='message '+role;
  if(role==='assistant'){
    const linkPattern=/\\[([^\\]]+)\\]\\((https?:\\/\\/[^)\\s]+)\\)/g;
    let last=0, match;
    while((match=linkPattern.exec(text))!==null){
      item.appendChild(document.createTextNode(text.slice(last,match.index)));
      const link=document.createElement('a');
      link.href=match[2]; link.textContent=match[1]; link.target='_blank'; link.rel='noopener noreferrer';
      item.appendChild(link); last=linkPattern.lastIndex;
    }
    item.appendChild(document.createTextNode(text.slice(last).replace(/\\*\\*(.*?)\\*\\*/g,'$1')));
  }else{item.textContent=text;}
  messages.appendChild(item);
  messages.scrollTop=messages.scrollHeight;
  return item;
}
async function checkHealth(){
  try{
    const response=await fetch('/api/health');
    if(!response.ok)throw new Error('Health check failed');
    const data=await response.json();
    const model=data.model||{};
    modeLabel.textContent=(model.configured?'MODEL CONFIGURED · '+(model.model||'MODEL'):'MODEL NOT CONFIGURED')+' · WEB SEARCH READY';
  }catch{modeLabel.textContent='ENGINE STATUS UNKNOWN';}
}
async function sendMessage(text){
  const value=(text??input.value).trim();
  if(!value)return;
  welcome.hidden=true;
  addMessage('user',value);
  input.value='';
  input.style.height='auto';
  sendButton.disabled=true;
  const pending=addMessage('assistant','CRYSTAL is thinking…');
  try{
    const response=await fetch('/api/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({message:value,conversation_id:conversationId})});
    const data=await response.json();
    if(!response.ok)throw new Error(data.detail||'Request failed');
    conversationId=data.conversation_id;
    pending.textContent=data.reply.replace(/\\*\\*(.*?)\\*\\*/g,'$1');
  }catch(error){pending.textContent='Connection error: '+error.message+'. Check that the NYXCORE server is running.';}
  finally{sendButton.disabled=false;input.focus();}
}
form.addEventListener('submit',event=>{event.preventDefault();sendMessage();});
input.addEventListener('keydown',event=>{if(event.key==='Enter'&&!event.shiftKey){event.preventDefault();sendMessage();}});
input.addEventListener('input',()=>{input.style.height='auto';input.style.height=Math.min(input.scrollHeight,130)+'px';});
document.querySelectorAll('[data-prompt]').forEach(button=>button.addEventListener('click',()=>sendMessage(button.dataset.prompt)));
checkHealth();
