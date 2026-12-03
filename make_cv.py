"""Create the public English CV. Requires PyMuPDF; no original private PDFs are copied."""
import json
from pathlib import Path
import fitz

root = Path(__file__).resolve().parent
data = json.loads((root/'profile.json').read_text())
doc = fitz.open()
page = doc.new_page(width=595, height=842)
y = 45
ink = (0.12, 0.17, 0.21)
green = (0.08, 0.32, 0.53)
muted = (0.34, 0.40, 0.43)

def lines(text, size=10, font='helv', color=ink, gap=3):
    global y
    words = text.split()
    current = ''
    for word in words:
        trial = (current+' '+word).strip()
        if fitz.get_text_length(trial,fontname=font,fontsize=size)>505:
            page.insert_text((45,y),current,fontname=font,fontsize=size,color=color)
            y += size+gap
            current=word
        else: current=trial
    if current:
        page.insert_text((45,y),current,fontname=font,fontsize=size,color=color)
        y += size+gap

def section(title):
    global y
    y += 12
    lines(title.upper(),10.5,'hebo',green)
    page.draw_line((45,y-5),(550,y-5),color=(0.82,0.88,0.85),width=.6)
    y += 7

lines('WEI SHAN',25,'hebo')
y += 4
lines('Ph.D. Student | South China University of Technology',11,'helv',green)
lines(data['email']+' | Guangzhou, China',9,'helv',muted)
lines('blacktreeboom.github.io',9,'helv',green)
section('Selected competition achievement')
lines('Third Place Worldwide | NeurIPS 2026 RoboSyn-Challenge',10,'hebo')
lines('SLA-TriMix: Real-guided synthetic data generation and three-stage training for bimanual manipulation.',9.5,'helv',muted)
lines('Team report registered as a NeurIPS 2026 workshop contribution.',9.5,'helv',muted)
section('Research interests')
lines('Embodied intelligence, robot learning, reliable manipulation, vision-language-action policy execution, and physical understanding and memory from visual feedback.')
section('Education')
for title,detail in [
('2024.09 - present | South China University of Technology','Ph.D. student, Information and Communication Engineering. School of Future Technology. Advisor: Prof. Cen Chen.'),
('2021.09 - 2024.07 | Southern University of Science and Technology','Biology, with a focus on Brain Science and Cognition. School of Medicine.'),
('2016.09 - 2021.07 | Central South University','Biomedical Engineering. Xiangya School of Basic Medical Sciences.')]:
    lines(title,10,'hebo'); lines(detail,9.5,'helv',muted); y += 4
section('Experience')
for title,detail in [
('2024.09 - 2025.07 | Algorithm Intern, Richinfo Technology','AI Product R&D: knowledge bases, AI agent product design, prompt engineering, and large-model deployment and fine-tuning.'),
('2022.09 - 2023.03 | Data Analyst, Shenzhen Kangning Hospital','UK Biobank and population health data analysis, regression, survival analysis, and scientific visualization.'),
('2018.08 - 2019.10 | Hunan Shihua Changxing Network Technology','Executive Director and General Manager. Online tourism and VR project development and operations.')]:
    lines(title,10,'hebo'); lines(detail,9.5,'helv',muted); y += 4
section('Selected publications')
for p in data['publications']:
    author = p['authors'][0] + ' et al.'
    if not p['first_author']:
        author += f" (Wei Shan, author {p['authors'].index('Wei Shan') + 1} of {len(p['authors'])})"
    lines(author+' '+p['title']+'.',9,'helv')
    lines(p['journal']+', '+str(p['year'])+'. DOI: '+p['doi'],8.5,'helv',green)
    y += 5
section('Selected honor')
lines('Outstanding Graduate, Southern University of Science and Technology.',9.5)
assert y < 800, f'CV overflow: {y}'
page.insert_text((45,814),'Public academic CV | Updated December 2026',fontsize=8,color=muted)
doc.set_metadata({'title':'Wei Shan - Public Academic CV','author':'Wei Shan','subject':'Academic profile'})
doc.save(root/'dist/assets/wei-shan-cv.pdf',garbage=4,deflate=True)
print('Created public CV; bottom coordinate:',round(y,1))
