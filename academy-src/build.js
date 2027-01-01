// يبني content.json + index.html (الموقع والتطبيق). شغّله: node build.js
const fs=require("fs"),path=require("path");const V=+(fs.readFileSync("version.txt","utf8"));
const units=JSON.parse(fs.readFileSync("units.json","utf8"));const {estate,add}=require("./estate.js");
units.forEach(u=>u.qs.push(...(add[u.id]||[])));units.unshift(estate);
const ids=new Set();units.forEach(u=>u.qs.forEach(q=>{if(ids.has(q.id))throw "dup "+q.id;ids.add(q.id);if(q.t==="mcq"&&!(q.a>=0&&q.a<q.o.length))throw "bad "+q.id;if(q.t==="fill"&&!q.q.includes("____"))throw "fill "+q.id;}));
const C={v:V,units,plan:require("./plan.js"),figs:JSON.parse(fs.readFileSync("figs.json","utf8"))};
units.forEach(u=>u.qs.forEach(q=>{if(q.fig&&!C.figs[q.fig])throw "fig "+q.fig;}));C.plan.sessions.forEach(s=>{if(s.fig&&!C.figs[s.fig])throw "fig "+s.fig;});
const json=JSON.stringify(C).replace(/</g,"\\u003c");
let t=fs.readFileSync("app.html","utf8").replace("/*FONTS*/",()=>fs.readFileSync("fonts.css","utf8")).replace('"__CONTENT__"',()=>json);
fs.writeFileSync("../academy/content.json",json);fs.writeFileSync("../academy/index.html",t);
fs.writeFileSync("../android/app/src/main/assets/index.html",t.replace('<link rel="manifest" href="manifest.webmanifest">',"").replace(/<link rel="apple-touch-icon"[^>]*>/,""));
let sw=fs.readFileSync("sw.js","utf8").replace("__V__",V);fs.writeFileSync("../academy/sw.js",sw);
console.log("v"+V,ids.size+" سؤال",C.plan.sessions.length+" جلسة",(t.length/1024|0)+"KB");
