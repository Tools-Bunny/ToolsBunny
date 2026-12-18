from pathlib import Path
from bs4 import BeautifulSoup
R=Path(__file__).resolve().parents[1]
# Remove obsolete location-based pricing language from the California state row.
p=R/'lead-follow-up-service-areas-all-50-states'/'index.html'
s=BeautifulSoup(p.read_text(),'html.parser')
ca=s.find(id='california')
if ca:
    tr=ca.find_parent('tr')
    cells=tr.find_all(['td','th'])
    if len(cells)>1:
        cells[1].string='Year-round pool and strong solar demand; long cooling season (HVAC peak summer).'
p.write_text(str(s))
# Fix all nav/footer labels, including emoji-prefixed links.
for p in [*R.rglob('index.html'), R/'404.html']:
    if not p.exists(): continue
    s=BeautifulSoup(p.read_text(),'html.parser'); changed=False
    for a in s.find_all('a'):
        txt=a.get_text(' ',strip=True)
        if 'Live demo' in txt:
            for node in list(a.find_all(string=True)):
                if 'Live demo' in str(node):
                    node.replace_with(str(node).replace('Live demo','Interactive walkthrough')); changed=True
        if 'Watch Live Demo' in txt:
            for node in list(a.find_all(string=True)):
                if 'Watch Live Demo' in str(node):
                    node.replace_with(str(node).replace('Watch Live Demo','Explore Interactive Walkthrough')); changed=True
    # Replace remaining visible timing claims only; do not alter legal/analytics timestamps.
    for node in list(s.find_all(string=True)):
        text=str(node)
        if 'within 60 seconds' in text.lower():
            new=text.replace('within 60 seconds','promptly after the configured trigger, subject to setup and carrier delivery')
            new=new.replace('Within 60 seconds','Promptly after the configured trigger, subject to setup and carrier delivery')
            node.replace_with(new); changed=True
        elif 'within a minute' in text.lower():
            node.replace_with(text.replace('within a minute','promptly, subject to setup and carrier delivery')); changed=True
    for m in s.find_all('meta'):
        for attr in ('content',):
            val=m.get(attr)
            if val and 'within 60 seconds' in val.lower():
                m[attr]=re.sub(r'within 60 seconds','promptly after the configured trigger, subject to setup and carrier delivery',val,flags=re.I); changed=True
            if val and 'within a minute' in val.lower():
                m[attr]=re.sub(r'within a minute','promptly, subject to setup and carrier delivery',val,flags=re.I); changed=True
    if changed: p.write_text(str(s))
# Update page metadata across all meta tags on the homepage and missed-call page.
for slug,title,desc in [
 ('home','Contractor Lead Follow-Up & Automation | ToolsBunny','Done-for-you lead follow-up for US contractors: missed-call responses, estimate reminders and customer reactivation. Explore the 30-day free trial.'),
 ('missed-call-text-back-for-contractors','Missed Call Text Back Service for Contractors | ToolsBunny','A done-for-you missed-call text-back and lead follow-up service for US contractors. Configure customer replies, hand-offs and estimate follow-up.'),
 ('how-missed-call-text-back-works','How Missed Call Text Back Works | ToolsBunny','Understand the steps, setup, hand-offs, consent and limits behind a contractor missed-call text-back workflow.'),
 ('missed-call-text-back-demo','Interactive Missed Call Text-Back Walkthrough | ToolsBunny','Explore an illustrative contractor workflow showing a missed call, sample text conversation, lead hand-off and estimate follow-up.')]:
 p=R/'index.html' if slug=='home' else R/slug/'index.html'
 s=BeautifulSoup(p.read_text(),'html.parser')
 if s.title: s.title.string=title
 for m in s.find_all('meta'):
  if m.get('name')=='description' or m.get('property')=='og:description' or m.get('name')=='twitter:description': m['content']=desc
  if m.get('property')=='og:title' or m.get('name')=='twitter:title': m['content']=title
 p.write_text(str(s))
