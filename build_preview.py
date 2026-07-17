#!/usr/bin/env python3
import glob,os,re,subprocess,html
HERE=os.path.dirname(os.path.abspath(__file__))
BASE=os.path.expanduser("~/Desktop/Online Ed")
CUR=os.path.join(BASE,"Policies_Upload","5000")
NEW=os.path.join(BASE,"Policies_Upload_StructFirst","5000")
IMG=os.path.join(HERE,"img"); os.makedirs(IMG,exist_ok=True)
SOFFICE="/opt/homebrew/bin/soffice"; RES="100"
docs=sorted(os.path.basename(f) for f in glob.glob(NEW+"/*.docx"))
def code(n): m=re.match(r'^([A-Z]+)\s*(\d+)',n); return m.group(1)+m.group(2)
tmp=os.path.join(HERE,"_pdf"); os.makedirs(tmp,exist_ok=True)
for label,folder in [("cur",CUR),("new",NEW)]:
    files=[os.path.join(folder,n) for n in docs]
    subprocess.run([SOFFICE,"--headless","--convert-to","pdf","--outdir",tmp]+files,capture_output=True,timeout=600)
    for n in docs:
        c=code(n)
        for f in glob.glob(os.path.join(IMG,f"{c}_{label}-*.png")): os.remove(f)
        pdf=os.path.join(tmp,os.path.splitext(n)[0]+".pdf")
        if os.path.exists(pdf):
            subprocess.run(["pdftoppm","-png","-r",RES,pdf,os.path.join(IMG,f"{c}_{label}")],capture_output=True)
import shutil; shutil.rmtree(tmp,ignore_errors=True)
def pages(pfx):
    hits=glob.glob(os.path.join(IMG,pfx+"-*.png"))
    return [os.path.basename(f) for f in sorted(hits,key=lambda x:int(re.search(r'-(\d+)\.png$',x).group(1)))]
def esc(s): return html.escape(s,quote=True)
secs=[]; toc=[]
for n in docs:
    c=code(n); cur=pages(c+"_cur"); new=pages(c+"_new"); np=max(len(cur),len(new))
    toc.append(f'<a href="#{c}" style="margin:2px 7px;color:#003366;text-decoration:none;font-size:13px;">{esc(c[:2]+" "+c[2:])}</a>')
    rows=[]
    for i in range(np):
        l=(f'<img src="img/{cur[i]}" style="width:100%;border:2px solid #b3771a;display:block;">' if i<len(cur) else '<div style="padding:30px;color:#9aa;text-align:center;">(no page)</div>')
        r=(f'<img src="img/{new[i]}" style="width:100%;border:2px solid #1d6b3f;display:block;">' if i<len(new) else '<div style="padding:30px;color:#9aa;text-align:center;">(no page)</div>')
        rows.append(f'<tr><td width="50%" style="vertical-align:top;padding:8px;"><div style="background:#b3771a;color:#fff;font-size:11px;font-weight:700;padding:4px 9px;border-radius:5px 5px 0 0;">CURRENT · p{i+1}</div>{l}</td><td width="50%" style="vertical-align:top;padding:8px;"><div style="background:#1d6b3f;color:#fff;font-size:11px;font-weight:700;padding:4px 9px;border-radius:5px 5px 0 0;">STRUCTURE-FIRST · p{i+1}</div>{r}</td></tr>')
    secs.append(f'<section id="{c}" style="margin:0 0 34px;border:1px solid #d7dee7;border-radius:9px;overflow:hidden;"><div style="background:#003366;color:#fff;padding:11px 17px;position:sticky;top:0;z-index:5;"><b style="font-size:16px;">{esc(os.path.splitext(n)[0])}</b> <a href="#top" style="float:right;color:#cdd9e8;font-size:12px;text-decoration:none;">↑ top</a></div><table width="100%" style="border-collapse:collapse;">{"".join(rows)}</table></section>')
page=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Word Styles Preview</title></head>
<body style="margin:0;background:#eef1f5;font-family:'Segoe UI',Arial,sans-serif;color:#1a2733;" id="top">
<div style="max-width:1200px;margin:0 auto;padding:24px 16px;">
<div style="background:#003366;color:#fff;border-radius:9px;padding:20px 24px;margin-bottom:14px;">
<div style="font-size:22px;font-weight:700;">Word Styles Approach Structure-First Diligent Meeting Format &mdash; Style Preview (10 docs)mdash; Preview (10 docs)mdash; Preview (10 docs)</div>
<div style="font-size:14px;color:#cdd9e8;margin-top:4px;">LEFT = current formatting &middot; RIGHT = real Heading 1/2/3 styles + real Word lists (clean sequences auto-converted, irregular ones kept literal), no page furniture, accessible tags)</div></div>
<div style="background:#fff;border-radius:9px;padding:14px 20px;margin-bottom:14px;font-size:13px;line-height:1.9;">{"".join(toc)}</div>
{"".join(secs)}</div></body></html>'''
open(os.path.join(HERE,"index.html"),"w").write(page)
print("built preview:",len(docs),"docs")
