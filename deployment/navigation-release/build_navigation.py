from pathlib import Path
import re,json,sys
base=Path(sys.argv[1]);out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
header='''<header id="ime-site-header"><a class="ime-logo" href="/" aria-label="IronMind Elite home"><img src="/ironmind-elite-logo.jpeg" alt="IronMind Elite" width="200" height="110"></a><nav class="ime-nav" aria-label="Main navigation"><details class="ime-about"><summary>About <span class="ime-chevron" aria-hidden="true">▾</span></summary><div class="ime-about-links"><a href="/#kenny" aria-label="Meet Kenny">Meet Kenny</a><a href="/speaking/" aria-label="Speaking Engagements">Speaking Engagements</a><a href="/certification/" aria-label="Trainer Certification">Trainer Certification</a><a href="https://podcast.ironmindelite.com/#about" aria-label="Podcast">Podcast</a></div></details><a class="ime-login" href="/login/">Log In</a></nav></header>'''
assets='<link rel="stylesheet" href="/assets/site-header-v1.css"><script src="/assets/site-header-v1.js" defer></script>'
report=[]
for p in sorted(base.rglob('*.html')):
 s=p.read_text();name=p.relative_to(base).as_posix()
 if re.search(r'http-equiv=[\"\x27]refresh',s,re.I):continue
 original=s;removed=[]
 # Two older page families use standalone navigation before the content header.
 if name in ['gift/index.html','elite-score/index.html']:
  pattern=r'<nav\b[^>]*id="site-nav"[^>]*>.*?</nav>'
 else:pattern=r'<header\b[^>]*>.*?</header>'
 match=re.search(pattern,s,re.S|re.I)
 if match:
  assert not (name not in ['gift/index.html','elite-score/index.html'] and 'class="hero"' in match.group()),name
  removed.append(match.group());s=s[:match.start()]+header+s[match.end():]
 else:
  s,n=re.subn(r'(<body\b[^>]*>)',r'\1'+header,s,count=1,flags=re.I);assert n==1,name
 # Remove separate duplicate global navigation, retaining page-local review/tool controls.
 for pattern in [r'<nav\b[^>]*class="public-nav"[^>]*>.*?</nav>',r'<nav\b[^>]*id="navbar-a1b2"[^>]*>.*?</nav>']:
  def remove(m):removed.append(m.group());return ''
  s=re.sub(pattern,remove,s,flags=re.S|re.I)
 s,n=re.subn(r'</head>',assets+'</head>',s,count=1,flags=re.I);assert n==1,name
 # Everything outside navigation and its asset references must be byte-identical.
 expected=original
 for block in removed:expected=expected.replace(block,'',1)
 actual=s.replace(header,'',1).replace(assets,'',1)
 assert actual==expected,name
 assert s.count('id="ime-site-header"')==1,name
 # Live HTML has Netlify's registration attribute stripped; restore it for republication.
 s=re.sub(r'<form\b[^>]*>',lambda m:m.group()[:-1]+' data-netlify="true">' if re.search(r'\bname=',m.group(),re.I) and re.search(r'\bmethod=[\"\x27]post',m.group(),re.I) and 'data-netlify' not in m.group() else m.group(),s,flags=re.I)
 target=out/name;target.parent.mkdir(parents=True,exist_ok=True);target.write_text(s);report.append({'path':'/'+name,'removed_navigation_blocks':len(removed)})
# Old homepage menu helper must tolerate its removed controls.
p=base/'script.js';s=p.read_text();(out/'script.js').write_text("{const menu=document.querySelector('.mobile-toggle'),nav=document.querySelector('#nav');if(menu&&nav){"+s[s.index("menu.addEventListener"):]+"}}\n")
(out.parent/'build-report.json').write_text(json.dumps(report,indent=2));print('Updated',len(report),'pages; page bodies and content headers preserved.')
