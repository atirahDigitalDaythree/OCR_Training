const form=document.querySelector("#ocrForm"), fileInput=document.querySelector("#file");
let lastResult=null;
fileInput.addEventListener("change",()=>document.querySelector("#fileName").textContent=fileInput.files[0]?.name||"No file selected");
form.addEventListener("submit",async e=>{
 e.preventDefault(); const file=fileInput.files[0]; if(!file)return;
 const btn=document.querySelector("#submitBtn"), status=document.querySelector("#status"), msg=document.querySelector("#message"), out=document.querySelector("#result");
 btn.disabled=true;btn.textContent="Processing…";status.textContent="Processing";status.className="badge text-bg-info";msg.textContent="Reading and validating document…";out.classList.add("d-none");
 const data=new FormData();data.append("file",file);
 try{
  const res=await fetch(`/api/ocr?profile=${encodeURIComponent(document.querySelector("#profile").value)}`,{method:"POST",body:data});
  const json=await res.json();if(!res.ok)throw new Error(json.detail||"OCR request failed");
  lastResult=json;out.textContent=JSON.stringify(json,null,2);out.classList.remove("d-none");msg.textContent=json.review_required?"Some fields need human review. Do not rely on unverified values.":"OCR completed. Verify the result against the original document.";
  status.textContent=json.review_required?"Review required":"Completed";status.className="badge "+(json.review_required?"text-bg-warning":"text-bg-success");
  document.querySelector("#copyBtn").disabled=false;document.querySelector("#downloadBtn").disabled=false;
 }catch(err){msg.textContent=err.message;status.textContent="Failed";status.className="badge text-bg-danger"}
 finally{btn.disabled=false;btn.textContent="Run OCR"}
});
document.querySelector("#copyBtn").onclick=()=>lastResult&&navigator.clipboard.writeText(JSON.stringify(lastResult,null,2));
document.querySelector("#downloadBtn").onclick=()=>{if(!lastResult)return;const a=document.createElement("a");const url=URL.createObjectURL(new Blob([JSON.stringify(lastResult,null,2)],{type:"application/json"}));a.href=url;a.download="neuroocr-result.json";a.click();URL.revokeObjectURL(url)};
