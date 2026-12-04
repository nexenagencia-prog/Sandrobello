import re, html, json, pathlib, shutil, subprocess
from html.parser import HTMLParser
root=pathlib.Path(__file__).parent
out=root/'dist'
out.mkdir(exist_ok=True)
source=subprocess.check_output(['curl','-fLsS','--max-time','45','https://try-applied.framer.website/']).decode('utf-8')
head,b=source.split('<body',1)
mapping=json.loads("[\"Conheça minha trajetória\",\"Sandro Bello.\",\"Escritor, empresário e estrategista cognitivo de negócios. Mais de 20 anos de atuação em imagem, comunicação e posicionamento.\",\"Experiência\",\"Mais de 20 anos\",\"Atuação\",\"Branding · Networking\",\"Nova obra\",\"2027\",\"Conheça\",\"Sandro Bello\",\"Escritor e empresário\",\"20+\",\"Anos de atuação\",\"02\",\"Obras autorais\",\"03\",\"Iniciativas empresariais\",\"Áreas de atuação\",\"01 — Visão\",\"A inteligência de compreender o raciocínio humano.\",\"01\",\"Branding e percepção\",\"Construção de posicionamento a partir da comunicação, da imagem e do comportamento humano.\",\"02\",\"Networking estratégico\",\"Construção de oportunidades por meio de relações profissionais e conversas relevantes.\",\"03\",\"Cognição e comunicação\",\"Estudo dos padrões de raciocínio, crenças e decisões nas relações humanas.\",\"04\",\"Tecnologia e negócios\",\"Inteligência artificial aplicada à comunicação e ao desenvolvimento de competências profissionais.\",\"02 — Sobre\",\"Sandro Bello — escritor e empresário\",\"Mais de 20 anos entre empresários, lideranças, personalidades da televisão e grandes players do mercado digital.\",\"Anos de atuação\",\"Obras autorais\",\"Iniciativas empresariais\",\"Atua na construção de oportunidades por meio do branding e do networking, estudando a comunicação humana e os diferentes níveis de consciência cognitiva.\",\"03 — Trajetória\",\"Experiências que conectam pessoas e negócios\",\"01\",\"Imagem e posicionamento\",\"Branding\",\"02\",\"Equipe de lançamento de Pablo Marçal · 2021\",\"Mercado digital\",\"03\",\"Estratégia de imagem de Lincoln Nunes\",\"04\",\"Consultoria a Júlio Rocha\",\"05\",\"Agenciamento de Theo Becker\",\"06\",\"Fotografia de Jordan Belfort\",\"Fotografia\",\"04 — Pesquisa\",\"As áreas que conectam minha trajetória\",\"Campos de estudo\",\"Cognição e comportamento\",\"Pesquisa\",\"Comunicação e branding\",\"Prática\",\"Inteligência artificial\",\"Tecnologia\",\"Estudos em psicanálise, neurociência, comportamento, hipnose clínica, PNL e negociação de reféns, além de graduação em Marketing em andamento.\",\"Áreas de interesse\",\"01\",\"Cognição humana\",\"Estudos\",\"02\",\"Comunicação interpessoal\",\"03\",\"Branding e networking\",\"Negócios\",\"04\",\"Inteligência artificial\",\"Tecnologia\",\"05 — Perspectiva\",\"O que orienta meu trabalho\",\"Minha atuação\",\"Construção de oportunidades por meio do networking\",\"Interpretação da comunicação verbal e não verbal\",\"Estudo da origem de crenças e padrões de raciocínio\",\"Branding e posicionamento profissional\",\"Minha pesquisa\",\"Mecanismos conscientes e inconscientes\",\"Comportamento e tomada de decisões\",\"Relações humanas no ambiente profissional\",\"Inteligência artificial aplicada aos negócios\",\"06 — Experiências\",\"Pessoas, projetos e relações profissionais\",\"Jordan Belfort\",\"Fotografia do verdadeiro Lobo de Wall Street, cuja história inspirou o filme protagonizado por Leonardo DiCaprio.\",\"Fotografia\",\"Mercado internacional\",\"Lincoln Nunes\",\"Atuação como estrategista de imagem do mentor de atletas do UFC e do futebol.\",\"Branding\",\"Posicionamento\",\"Júlio Rocha\",\"Consultoria ao ator sobre sua atuação profissional como palestrante.\",\"Consultoria\",\"Comunicação\",\"Theo Becker\",\"Agenciamento e estratégia de lançamento de seu primeiro livro, com planejamento de apresentação no The Noite, do SBT.\",\"Agenciamento\",\"Televisão\",\"Pablo Marçal\",\"Participação na equipe de lançamento em 2021.\",\"Lançamento\",\"Mercado digital\",\"Relacionamentos profissionais\",\"Fotografia de Paulo Vieira, Michel Teló, Dilma Rousseff, Luiz Inácio Lula da Silva, Elaine Orives e Andressa Malinski.\",\"Sandro Bello\",\"Imagem e networking\",\"07 — Livros\",\"Duas obras. Uma investigação sobre a mente humana.\",\"PRIMEIRA OBRA\",\"A Mente que Habita o Branding\",\"Livro\",\"O visível controlando o invisível\",\"Branding e percepção\",\"Raciocínio e tomada de decisões\",\"Comunicação visual\",\"Comportamento humano\",\"Posicionamento\",\"Publicado pela RTigre Editora.\",\"2027\",\"SEGUNDA OBRA\",\"A Cognição por Trás da Fala\",\"Lançamento previsto para 2027\",\"Arquitetura do raciocínio humano\",\"Padrões cognitivos\",\"Origem das crenças\",\"Mecanismos conscientes e inconscientes\",\"Comunicação e decisões\",\"Uma investigação sobre o raciocínio por trás da fala.\",\"08 — Sobre os projetos\",\"Conheça as iniciativas\",\"O que é a Talkers?\",\"Agência de palestrantes fundada por Sandro Bello, que reúne nomes do empreendedorismo, da televisão e do mercado digital.\",\"O que é a Revista Players?\",\"Veículo editorial dedicado ao universo empresarial, negócios, branding, liderança e tecnologia.\",\"O que é a NOZA?\",\"Plataforma de inteligência artificial voltada à análise da comunicação humana e ao desenvolvimento de competências em reuniões de negócios.\",\"Qual é a nova obra?\",\"A Cognição por Trás da Fala, prevista para 2027.\",\"Quais são suas formações?\",\"Hipnose clínica, Master em PNL e negociação de reféns, estudos em psicanálise e graduação em Marketing em andamento.\",\"Como entrar em contato?\",\"Entre em contato pelo Instagram ou WhatsApp para conversar sobre projetos e oportunidades.\",\"Vamos conversar.\",\"Conexões, projetos e novas oportunidades.\",\"Sandro Bello · Brasil\",\"Escritor, empresário e estrategista cognitivo de negócios.\",\"TRAJETÓRIA\",\"PROJETOS\",\"Social\",\"CONTATO\",\"Site de\",\"Sandro Bello\",\"Sandro Bello.\",\"Sandro Bello — site institucional.\"]")
bio="<p>Com mais de 20 anos de atuação no mercado de imagem, comunicação e posicionamento, Sandro Bello construiu sua trajetória profissional entre empresários, lideranças, personalidades da televisão e grandes players do mercado digital brasileiro.</p><p>Atua na construção de oportunidades de negócios por meio do branding e do networking, utilizando estratégias de interpretação do comportamento humano, da comunicação e dos diferentes níveis de consciência cognitiva do interlocutor, abordagens que integram sua nova obra, prevista para 2027.</p><p>Em 2021, integrou a equipe de lançamento de Pablo Marçal. Atuou como estrategista de imagem de Lincoln Nunes, mentor de atletas do UFC e do futebol, e prestou consultoria ao ator Júlio Rocha sobre sua atuação como palestrante.</p><p>Atualmente, é agente do ator e palestrante Theo Becker, para quem desenvolveu a estratégia de lançamento de seu primeiro livro, planejando sua apresentação ao vivo no programa The Noite, com Danilo Gentili, no SBT, ocasião que marcará a quarta participação do ator no programa.</p><p>Entre os destaques de sua trajetória como fotógrafo está Jordan Belfort, o verdadeiro Lobo de Wall Street, cuja história deu origem ao filme de repercussão mundial O Lobo de Wall Street, protagonizado por Leonardo DiCaprio.</p><p>Também fotografou personalidades como Paulo Vieira, Michel Teló, Dilma Rousseff, Luiz Inácio Lula da Silva, Elaine Orives, Lincoln Nunes e Andressa Malinski, entre outras figuras de relevância nacional e internacional.</p><p>Sua rede de relacionamento profissional abrange empresários, mentores, atores, apresentadores de televisão e lideranças de diferentes segmentos, incluindo Cristiane Cunha, Rodrigo Cardoso, Tathi Deândhela e Diógenes Lucca, ex-comandante do GATE, negociador de reféns que participou da operação responsável pela libertação de Silvio Santos e comentarista de segurança do Balanço Geral, da Record São Paulo, dentre outros empresários e celebridades.</p><p>É fundador da Talkers, agência de palestrantes que reúne grandes nomes do empreendedorismo nacional, personalidades da televisão, especialistas e grandes players do mercado digital.</p><p>Está à frente da Revista Players, veículo editorial dedicado ao universo empresarial, e é fundador da NOZA, plataforma de inteligência artificial voltada à análise da comunicação humana e ao desenvolvimento de competências profissionais em reuniões de negócios.</p><p>Autor do livro A Mente que Habita o Brand, prepara para 2027 o lançamento de sua segunda obra, A Cognição por Trás da Fala, dedicada à interpretação da arquitetura do raciocínio humano, à identificação de padrões cognitivos, à origem das crenças e aos mecanismos conscientes e inconscientes que influenciam a comunicação e a tomada de decisões.</p><p>Possui formações complementares em hipnose clínica, Master em Programação Neurolinguística e negociação de reféns, além de estudos em psicanálise e graduação em Marketing em andamento.</p><p>Seus estudos concentram-se na cognição humana, na neurociência, na psicologia, no comportamento, na comunicação, no branding e na inteligência artificial aplicada aos negócios.</p><p>Em sua atuação, aborda a leitura cognitiva das relações profissionais, a interpretação da linguagem verbal e não verbal, a comunicação interpessoal e a construção de oportunidades por meio do networking.</p><p>Sua proposta é ensinar a compreender o raciocínio que existe por trás da fala e aplicar esse conhecimento às relações humanas e aos negócios.</p>"
pat=r'(<(h[1-6]|p)\b[^>]*>)(.*?)(</\2>)'
def plain(s):return html.unescape(re.sub('<[^>]+>','',s)).strip()
seen=[]
for m in re.finditer(pat,b,re.S):
 t=plain(m[3])
 if t and t not in seen:seen.append(t)
assert len(seen)==165, 'Original template changed: '+str(len(seen))
assert seen[1].startswith('Ship AI features') and seen[40]=='03 — Curriculum', 'Template changed'
def change(m):
 t=plain(m[3])
 if t not in seen:return m[0]
 n=seen.index(t)
 v=mapping[n]
 if n==39:
  return m[1]+html.escape(v)+m[4]+'<details class="sb-biography"><summary>Biografia completa</summary>'+bio+'</details>'
 if 'opacity:0.001' in m[3]:
  return m[1]+' '.join('<span style="white-space:nowrap">'+''.join('<span class="sb-letter" style="display:inline-block">'+html.escape(c)+'</span>' for c in w)+'</span>' for w in v.split())+m[4]
 return m[1]+html.escape(v)+m[4]
b=re.sub(pat,change,b,flags=re.S)
# Replace the empty original portrait component (a runtime-only canvas) with the author's photograph.
portrait=r'(<div class="framer-mwaoct-container"[^>]*>)'
b,n=re.subn(portrait,r'\1<figure class="sb-author-portrait"><img src="/images/retrato.webp" alt="Sandro Bello" decoding="async" loading="lazy"></figure>',b,count=1)
assert n==1,'Portrait mount not found'
# Insert editorial book feature in the existing books section.
book='<figure class="sb-book-feature"><div class="sb-book-art"><img src="/images/livro.jpg" alt="Livro A Mente que Habita o Branding, de Sandro Bello" loading="lazy" decoding="async"></div><figcaption><span>OBRA PUBLICADA</span><h3>A Mente que Habita o Branding</h3><p>Uma investigação sobre o modo como a percepção, o comportamento humano e as experiências influenciam a construção de marcas e as decisões.</p></figcaption></figure>'
b,n=re.subn(r'(<div class="framer-1eaes24"[^>]*>\s*<div[^>]*data-framer-name="Content Container"[^>]*>)',lambda m:m[1]+book,b,count=1)
assert n==1,'Book feature mount not found'
# Editorial copy, preserving the overall reference structure.
b=b.replace('Conheça minha trajetória','Imagem, cognição e negócios').replace('03 — Trajetória','03 — Conexões').replace('Experiências que conectam pessoas e negócios','O que conecta minha trajetória').replace('06 — Experiências','06 — Relações e experiências').replace('Pessoas, projetos e relações profissionais','Pessoas e histórias que fazem parte da minha trajetória')
for a,v in {'Curriculum':'Trajetória','Pricing':'Livros','Enroll Now':'Contato','Enroll for Oct 5 Bootcamp':'Conheça Sandro','See Curriculum':'Trajetória','Enroll in Core':'Conhecer livro','Apply for Mentorship':'Conhecer nova obra','Join the waitlist':'Entrar em contato','About Howard':'Sobre Sandro','X / Twitter':'Instagram','LinkedIn':'WhatsApp','Youtube':'Instagram','Privacy Policy':'Contato','Cookie Policy':'Sobre','Applied.':'Sandro Bello.'}.items():b=b.replace('>'+a+'<','>'+v+'<')
# Preserve published layout, breakpoint classes, CSS and font assets; disable original hydration to retain edited content.
s=head+'<body'+b
s=re.sub(r'<script\b[^>]*>.*?</script>','',s,flags=re.S)
s=re.sub(r'\sdata-framer-hydrate-v2="[^"]*"','',s)
s=re.sub(r'<title>.*?</title>','<title>Sandro Bello — Escritor e empresário</title>',s,flags=re.S)
s=re.sub(r'<meta name="description"[^>]*>','<meta name="description" content="Sandro Bello — escritor, empresário e estrategista cognitivo de negócios.">',s)
s=re.sub(r'<meta (?:property|name)="(?:og:|twitter:|framer-search-index)[^"]*"[^>]*>','',s)
s=re.sub(r'<link rel="canonical"[^>]*>','',s)
s=s.replace('<html dir="ltr">','<html dir="ltr" lang="pt-BR">')
s=s.replace('https://try-applied.framer.website/','/')
head,b=s.split('<body',1)
# Retain original geometry and only repair initial animation state.
b=b.replace('opacity:0.001','opacity:1').replace('opacity:0;','opacity:1;').replace('filter:blur(10px)','filter:blur(0px)')
# Replace photographs, instructor portrait and anonymous testimonials with Sandro's own material or neutral initials.
imgpat=r'<img\b[^>]*>'
unique=[]
for x in re.findall(imgpat,b):
 m=re.search(r'src="([^"]+)',x)
 if m:
  k=m[1].split('?')[0]
  if k not in unique:unique.append(k)
photos={0:'/wordmark.svg',2:'/images/retrato.webp',15:'/images/players.jpg',16:'/images/livro.jpg'}
(out/'wordmark.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 238 47"><text x="0" y="32" font-family="Arial,sans-serif" font-size="29" font-weight="600" letter-spacing="-1.5" fill="#fff">Sandro Bello.</text></svg>')
for i,label in enumerate(['JB','LN','JR','TB','PM','SB'],9):
 svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="12" fill="#16161d"/><text x="50" y="57" text-anchor="middle" font-family="Arial,sans-serif" font-size="30" fill="#82baff">'+label+'</text></svg>'
 (out/('person'+str(i)+'.svg')).write_text(svg)
 photos[i]='/person'+str(i)+'.svg'
# Replace partner marks with neutral institutional wordmarks, not implied affiliations.
for i,label in enumerate(['Talkers','Players','NOZA','Branding','Networking','Cognição'],3):
 svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 180 42"><text x="90" y="27" text-anchor="middle" font-family="Arial,sans-serif" font-size="20" font-weight="bold" fill="#a7a7aa">'+label+'</text></svg>'
 (out/('mark'+str(i)+'.svg')).write_text(svg)
 photos[i]='/mark'+str(i)+'.svg'
for i,k in enumerate(unique):
 if i not in photos:continue
 dest=photos[i]
 def swap(m):
  x=m[0]
  if k not in x:return x
  x=re.sub(r'\s+srcset="[^"]*"','',x)
  x=re.sub(r'src="[^"]*"','src="'+dest+'"',x,count=1)
  x=re.sub(r'alt="[^"]*"','alt=""',x)
  if dest.startswith('/images/') or dest.endswith('.svg'):
   x=x.replace('object-fit:cover','object-fit:contain')
  return x
 b=re.sub(imgpat,swap,b)
# Restore the author's photo after the generic image substitution.
# The inserted portrait is also present in the unique-image list, so it must not be overwritten by the initials mapping.
def author_photo(m):
 x=m[0]
 x=re.sub(r'\s+srcset="[^"]*"','',x)
 x=re.sub(r'src="[^"]*"','src="/images/retrato.webp"',x,count=1)
 x=re.sub(r'\s+alt(?:="[^"]*")?(?=\s|>)','',x)
 x=x.replace('<img','<img alt="Sandro Bello"',1)
 if 'style="' in x:
  x=re.sub(r'object-fit:\s*[^;"]+', 'object-fit:cover!important',x)
  x=re.sub(r'object-position:\s*[^;"]+', 'object-position:center 35%!important',x)
 return x
b,n_avatar=re.subn(r'(<div class="framer-1fb7qoo"[^>]*>\s*<div[^>]*>)(<img\b[^>]*>)',lambda m:m[1]+author_photo(re.match(imgpat,m[2])),b)
assert n_avatar>=1,'Author avatar mount not found'
b,n_portrait=re.subn(r'(<figure class="sb-author-portrait">)(<img\b[^>]*>)',lambda m:m[1]+author_photo(re.match(imgpat,m[2])),b)
assert n_portrait==1,'Author portrait mount not found'
def link(m):
 x=m[0]
 href=re.search(r'href="([^"]+)"',x)
 if not href:return x
 u=href[1]
 if u.startswith('#') or u=='/':return x
 if 'framerusercontent' in u:return x
 if 'instagram' in u or 'twitter' in u or 'linkedin' in u or 'youtube' in u:target='https://www.instagram.com/_sandrobello/'
 elif u.startswith('mailto:') or u.startswith('http') or u.startswith('/'):target='https://wa.me/5551985402367'
 else:return x
 return x[:href.start(1)]+target+x[href.end(1):]
b=re.sub(r'<a\b[^>]*>',link,b)
s=head+'<body'+b
extra='''<style>.sb-biography{margin-top:14px;color:#b8b8bb;max-width:100%;font-family:inherit}.sb-biography summary{cursor:pointer;color:inherit}.sb-biography p{font-size:14px;line-height:1.6;margin:14px 0}.sb-letter{animation:sbIn .65s both;animation-delay:calc(var(--i,0)*12ms)}@keyframes sbIn{from{opacity:0;transform:translateY(8px);filter:blur(5px)}to{opacity:1;transform:none;filter:none}}[data-framer-name="Made in Framer"],#framer-badge{display:none!important}.sb-expanded{height:auto!important;max-height:none!important;opacity:1!important;overflow:visible!important;display:flex!important}.sb-open{height:auto!important;overflow:visible!important}.sb-faq-extra{color:#aaa;font:14px/1.6 "Space Grotesk Variable",sans-serif;margin:12px 0;display:none}.sb-faq-extra.show{display:block}@media(prefers-reduced-motion:reduce){.sb-letter{animation:none}}</style><script>document.querySelectorAll('.sb-letter').forEach((e,i)=>e.style.setProperty('--i',i%40));document.querySelectorAll('a[href^="#"]').forEach(a=>a.addEventListener('click',e=>{let t=document.getElementById(a.getAttribute('href').slice(1));if(t){e.preventDefault();t.scrollIntoView({behavior:'smooth'})}}));const qs=[['O que é a Talkers?','Agência de palestrantes fundada por Sandro Bello.'],['O que é a Revista Players?','Veículo editorial dedicado ao universo empresarial.'],['O que é a NOZA?','Plataforma de inteligência artificial para reuniões de negócios.'],['Qual é a nova obra?','A Cognição por Trás da Fala, prevista para 2027.'],['Quais são suas formações?','Hipnose clínica, Master em PNL, negociação de reféns, estudos em psicanálise e graduação em Marketing em andamento.'],['Como entrar em contato?','Entre em contato pelo Instagram ou WhatsApp.']];for(const [q,a] of qs){for(const p of document.querySelectorAll('p')){if(p.textContent.trim()!==q)continue;const row=p.parentElement.parentElement;row.style.cursor='pointer';row.setAttribute('tabindex','0');row.setAttribute('role','button');const d=document.createElement('div');d.className='sb-faq-extra';d.textContent=a;row.after(d);const toggle=()=>{d.classList.toggle('show');row.setAttribute('aria-expanded',d.classList.contains('show'));if(d.classList.contains('show')){let n=row.parentElement;for(let i=0;i<3&&n;i++,n=n.parentElement)n.classList.add('sb-open')}};row.addEventListener('click',toggle);row.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();toggle()}})}};</script>'''
s=s.replace('</body>',extra+'<link rel="stylesheet" href="/motion.css"><script defer src="/motion.js"></script><script type="module" src="/shader.mjs"></script></body>')
for asset in ('motion.css','motion.js','shader.mjs'):
 shutil.copy2(root/asset,out/asset)
# Bundle the published original liquid gradient fragment and fallback images locally.
shader_url='https://framerusercontent.com/sites/5MdSY1I8wdVvK6z7RQZYrI/LiquidGradient.DP59OK2M.mjs'
shader_source=subprocess.check_output(['curl','-fLsS','--max-time','30',shader_url]).decode()
fragments=re.findall(r'fragment:\s*`([\s\S]*?)`',shader_source)
assert len(fragments)>=2 and 'u_colors' in fragments[-1], 'Original shader unavailable'
(out/'hero-fragment.mjs').write_text('export default '+json.dumps(fragments[-1])+';')
for label,image_id in [('desktop','oNev7qRhTvb76oiIS307zc0A9YM'),('tablet','Dr6doi8OU73mpvE5kUPMMpBK2eg'),('mobile','4vMLm3o54LFfdOauZTndNtCxOig')]:
 try:
  subprocess.run(['curl','-fLsS','--max-time','15','https://framerusercontent.com/images/'+image_id+'.png','-o',str(out/('hero-'+label+'.png'))],check=True)
 except subprocess.CalledProcessError:
  print('Hero fallback image not available:',label)
(out/'index.html').write_text(s,encoding='utf-8')
shutil.copytree(root/'images',out/'images',dirs_exist_ok=True)
print('Built original Framer structure, '+str(len(s))+' bytes')
