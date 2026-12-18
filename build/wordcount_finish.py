from pathlib import Path
from bs4 import BeautifulSoup
R=Path(__file__).resolve().parents[1]
def add(slug,marker,body):
 p=R/slug/'index.html';s=BeautifulSoup(p.read_text(),'html.parser')
 if s.main.find(id=marker):return
 x=BeautifulSoup(f'<section id="{marker}">{body}</section>','html.parser');s.main.append(x);p.write_text(str(s))
add('back-office-help-for-contractors','backoffice-final-notes','''<h2>Confirm the hand-off at the end of each task</h2><p>When a task is complete, the contractor should know where the updated record lives and whether any approval is still required. If a document is only a draft, label it clearly. If a field could not be verified, leave it for review rather than filling it with an assumption. This small discipline keeps outsourced support useful, traceable and safe for customer and financial records.</p>''')
add('get-more-google-reviews-for-contractors','reviews-final-notes','''<h2>Keep review requests consistent over time</h2><p>Review the process when the business adds a location, changes its Google Business Profile or updates its customer communication policy. Make sure each request uses the correct profile link and that employees know how to route complaints. A consistent, neutral request process is easier to manage and more credible than one-off campaigns that only contact selected customers.</p>''')
add('lead-follow-up-service-areas-all-50-states','areas-final-notes','''<h2>Confirm coverage before a workflow is activated</h2><p>A contractor should identify the exact ZIP codes, counties or towns it serves and the services available in each area. A lead outside the service area should not be offered an appointment. If coverage changes seasonally, update the workflow and the website. Accurate coverage information helps customers reach the right business and prevents the follow-up process from creating work the contractor cannot accept.</p>''')
add('past-customer-reactivation-campaigns','reactivation-final-notes','''<h2>Use a clear campaign owner</h2><p>Name the person who approves the audience, checks the message and handles replies. Keep a record of the campaign date and the reason each group was selected. If the owner changes, make sure the next person can understand the rules without reconstructing the process from old messages. Clear ownership prevents repeat sends and helps the business respond when a customer asks why they were contacted.</p>''')
for f in sorted(R.rglob('index.html')):
 s=BeautifulSoup(f.read_text(),'html.parser')
 if s.main: print(f'{len(s.main.get_text(" ",strip=True).split()):4d} {f.relative_to(R)}')
