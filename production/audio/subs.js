const fs=require('fs');const film=fs.readFileSync('/home/user/4/film/index.html','utf8');
const a=film.indexOf('const SH = ['),b=film.indexOf('\n];\n',a);const E3=()=>null;const SH=eval(film.slice(a,b).replace('const SH = ','')+'\n]');
let acc=0,out=[],sc=[];SH.forEach(s=>{const o=s[7]||{};if(!sc.length||sc[sc.length-1][0]!==s[0])sc.push([s[0],acc]);(o.sub||[]).forEach(([x,y,t])=>out.push({start:acc+x,end:acc+y,text:t.replace(/<\/?i>/g,'')}));acc+=s[2];});
fs.writeFileSync('subs.json',JSON.stringify({lines:out,scenes:sc,total:acc+2},null,1));console.log(out.length,sc,acc+2);
