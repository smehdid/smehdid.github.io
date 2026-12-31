import base64,re,os,json
R='/workspace/work/ghsite'
def b64(p,mime): return f'data:{mime};base64,'+base64.b64encode(open(p,'rb').read()).decode()
FULL={}  # v10 parts removed from site 2026-12-29 (only latest version kept)
LITE={}
V11F={1:'1eAP9JRF3ny4al9h6gvTK7S4labi6Akoq',2:'1zPBBSS-K7onkBD_AwaQNFudMWo1V8cTs',3:'1B6-cIu2fUQ207OuOUZU8vFeP0Jikvtqh',4:'1We31psPCiVr9KQ2D2TI8nunrr3iRSo7Q',5:'172Zd41qCowTi40-Vm1jPacpInZMIZO8o'}
V11T={1:'v11b',2:'v11b3',3:'v11d',4:'v11',5:'v11c'}
V11L={1:'1Wcn91bNHn61GSirPx9vnABqGNMhXtKid',2:'1nGZHraROMyMu--mAVhgqdJ6C_BeGs-e2',3:'15QXEsXq0qzuQFpSFFtCX2II3kVCNHcw5',4:'10j20o8F6lIQkxhjpA-Ekyd67iTfAmp3Y',5:'1NeybDFqJ15-0sZGBxepAon0lEIqgYwdX'}
# home
if not os.path.exists('/tmp/r.webp'):
    _m=re.search(r'data:image/webp;base64,([A-Za-z0-9+/=]+)',open(f'{R}/gas/home.html').read());open('/tmp/r.webp','wb').write(base64.b64decode(_m.group(1)))
h=open(f'{R}/index.html').read()
h=h.replace('<link rel="stylesheet" href="hark-hero.css" />','<style>'+open(f'{R}/hark-hero.css').read()+'</style>')
h=h.replace('<link rel="stylesheet" href="hark.css" />','<style>'+open(f'{R}/hark.css').read()+'</style>')
h=re.sub(r'<script src="hark.js"[^>]*></script>',lambda m:'<script>'+open(f'{R}/hark.js').read()+'</script>',h)
h=h.replace('src="name-roundel-gold3d-1040.png"','src="'+b64('/tmp/r.webp','image/webp')+'"')
for a in ['hark.css','hark-hero.css','hark.js','name-roundel']: assert a not in h,a
h=re.sub(r'(<a [^>]*href="(?:https|mailto)[^"]*")',r'\1 target="_blank"',h)
open(f'{R}/gas/home.html','w').write(h)
# downloads
d=open(f'{R}/downloads/index.html').read()
for i in FULL:
    d=d.replace(f'src="thumbs/part-{i}.jpg"','src="'+b64(f'{R}/downloads/thumbs/part-{i}.jpg','image/jpeg')+'"')
    d=d.replace(f'<a class="btn" href="files/LC-Sarmayeh-Part-{i}.mp4" download>',f'<a class="btn dl" href="https://drive.google.com/uc?export=download&id={FULL[i]}" data-lite="https://drive.google.com/uc?export=download&id={LITE[i]}" target="_blank" rel="noopener">')
    d=d.replace(f'href="files/LC-Sarmayeh-Part-{i}.mp4" data-src=',f'href="#" data-fid="{FULL[i]}" data-src=')
for i in V11F:
    d=d.replace(f'src="thumbs/v11-part-{i}.jpg"','src="'+b64(f'{R}/downloads/thumbs/v11-part-{i}.jpg','image/jpeg')+'"')
    d=d.replace(f'<a class="btn" href="files/LC-Sarmayeh-{V11T.get(i,"v11")}-Part-{i:02d}.mp4" download>',f'<a class="btn dl" href="https://drive.google.com/uc?export=download&id={V11F[i]}" data-lite="https://drive.google.com/uc?export=download&id={V11L[i]}" target="_blank" rel="noopener">')
    d=d.replace(f'href="files/LC-Sarmayeh-{V11T.get(i,"v11")}-Part-{i:02d}.mp4" data-src=',f'href="#" data-fid="{V11F[i]}" data-src=')
d=d.replace("a.href=a.getAttribute('href').replace('.mp4','-720.mp4')","a.href=a.dataset.lite").replace("document.querySelectorAll('a[download]')","document.querySelectorAll('a.dl')")
css='<style>#pmI{display:none;width:100%;aspect-ratio:16/9;border:0;border-radius:14px;background:#000}.pm.gd #pmV,.pm.gd #pmL{display:none!important}.pm.gd #pmI{display:block}.pm.full.gd #pmI{height:100%;aspect-ratio:auto;border-radius:0}</style>'
d=d.replace('</head>',css+'</head>',1)
d=d.replace('<video id="pmV"','<iframe id="pmI" allow="autoplay; fullscreen" allowfullscreen></iframe><video id="pmV"')
js='''<script>(function(){var m=document.getElementById('pm'),I=document.getElementById('pmI'),t=document.getElementById('pmT');m.classList.add('gd');
document.querySelectorAll('.play').forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();e.stopImmediatePropagation();t.textContent=a.closest('.item').querySelector('strong').firstChild.textContent;I.src='https://drive.google.com/file/d/'+a.dataset.fid+'/preview';m.classList.add('on');},true)});
function stop(){I.src='about:blank'}document.getElementById('pmX').addEventListener('click',stop);m.addEventListener('click',function(e){if(e.target===m)stop()});document.addEventListener('keydown',function(e){if(e.key==='Escape')stop()});})();</script>
'''
d=d.replace('</body>',js+'</body>')
assert 'thumbs/' not in d and 'files/LC' not in d.split('data-src=')[0][-10:] 
open(f'{R}/gas/downloads.html','w').write(d)
print(len(h),len(d))
