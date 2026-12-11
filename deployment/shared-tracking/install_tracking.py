from pathlib import Path
import re,sys
source=Path(sys.argv[1]);out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
shared=Path(__file__).parent
gtm=(shared/'gtm-head.html').read_text();noscript=(shared/'gtm-body.html').read_text();tv=(shared/'tv-head.html').read_text()
report=[]
for p in sorted(source.rglob('*.html')):
 original=p.read_text();s=original
 def clean_script(m):
  block=m.group();return '' if ('GTM-NJPP38RN' in block or 'tag.brandcdn.com/autoscript/ironmindadvisors_vgxsuk0wntzwwgm9/IronMind_Advisors.js' in block)else block
 s=re.sub(r'<script\b[^>]*>.*?</script>',clean_script,s,flags=re.S|re.I)
 s=re.sub(r'<noscript\b[^>]*>.*?</noscript>',lambda m:''if 'GTM-NJPP38RN' in m.group()else m.group(),s,flags=re.S|re.I)
 # Keep the copied TV privacy comment with its one script block.
 s=s.replace('<!-- Tracking tag. Privacy policy: https://tag.brandcdn.com/privacy -->','').replace('<!-- Shared site tracking -->','')
 s,n=re.subn(r'(<head\b[^>]*>)',lambda m:m.group()+'\n<!-- Shared site tracking -->\n'+gtm+'\n',s,count=1,flags=re.I);assert n==1,p
 s,n=re.subn(r'(<body\b[^>]*>)',lambda m:m.group()+'\n'+noscript+'\n'+tv+'\n',s,count=1,flags=re.I);assert n==1,p
 assert s.count(gtm)==1 and s.count(tv)==1 and s.count(noscript)==1,p
 assert len([b for b in re.findall(r'<script\b[^>]*>.*?</script>',s,re.S|re.I)if 'GTM-NJPP38RN' in b])==1
 # Restore existing form declarations removed by Netlify's HTML processing.
 s=re.sub(r'<form\b[^>]*>',lambda m:m.group()[:-1]+' data-netlify="true">' if re.search(r'\bname=',m.group(),re.I) and re.search(r'\bmethod=[\"\x27]post',m.group(),re.I) and 'data-netlify' not in m.group()else m.group(),s,flags=re.I)
 target=out/p.relative_to(source);target.parent.mkdir(parents=True,exist_ok=True);target.write_text(s);report.append('/'+str(p.relative_to(source)))
print('Installed shared tracking on',len(report),'HTML pages.')
