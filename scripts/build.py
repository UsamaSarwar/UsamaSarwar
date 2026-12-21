"""Rebuilds README.md and the themed SVG cards in assets/cards.

Run from anywhere: python3 scripts/build.py (macOS, uses sips to shrink PNG logos).
Set USAMA_DEV to your usama.dev clone if it is not a sibling of this repo.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cards import *
P = "https://usama.dev/project/"
def cell(href, src, alt, w):
    return f'<a href="{href}"><img src="{src}" alt="{esc(alt)}" width="{w}" /></a>'

stats = [("2M+","Active Users Reached"),("14+ Years","Building Software"),("127+","Projects Delivered"),("41","Certifications")]
stat_html = ' '.join(f'<img src="{write("stat-"+str(i), stat(v,l, w=148))}" alt="{esc(v+" "+l)}" width="148" />' for i,(v,l) in enumerate(stats))

projects = [
 ("DigiHomeo","digihomeo","AI & Healthcare","/logos/digihomeo.png",None),
 ("GynaeHub","gynaehub","Maternal Healthcare","/logos/gynaehub.svg","/logos/gynaehub-dark.svg"),
 ("Pediatric Calculator","pediatric-calculator","Medical Web App","/logos/projects/pediatric-calculator-indigo.svg",None),
 ("IPTV","iptv","Live Streaming","/logos/projects/iptv-tv.svg",None),
 ("ViralVideo","viralvideo","Video Streaming","/logos/projects/viralvideo.png",None),
 ("Travel CRM","travel-crm-system","Enterprise CRM","/logos/projects/travel-crm.svg",None),
 ("OpenListings","openlistings","Marketplace","/logos/projects/openlistings.png",None),
 ("MRC Digital CRM","mrc-digital-crm","Enterprise CRM","/logos/mrc.svg",None),
 ("Uear Hearing","uear-hearing","Healthcare & CRM","/logos/uear.svg",None),
 ("Dr. Kulsoom Arif","dr-kulsoom-arif","Clinic Platform","/logos/projects/kulsoom.png",None),
 ("SupportGrove","supportgrove","Non-Profit","/logos/projects/supportgrove.png",None),
 ("Al-Shaafi","al-shaafi","Medical AI","/logos/projects/alshaafi.png",None),
 ("LoadWise","loadwise","Freight Logistics","/logos/projects/loadwise.png",None),
 ("Zeeshan Textile","zeeshan-textile","Manufacturing","/logos/zeesha-textile.svg",None),
 ("Bab-ul-Islam","bab-ul-islam","Islamic App","/logos/projects/babulislam.png",None),
 ("WhatsUp","whatsup","Deals App","/logos/projects/whatsup.png",None),
 ("Kids Reels","kids-reels","Kids Video App","/logos/projects/kidsreels.png",None),
 ("Dart Tutorials","dart-tutorials","Publication","/logos/tech/dart.svg",None),
 ("telegram","telegram","Flutter Package","/logos/projects/dart-telegram.svg",None),
 ("cmd","cmd","Flutter Package","/logos/projects/dart-cmd.svg",None),
]
proj_html = '\n'.join(cell(P+s, write("p-"+s, vcard(n,[c],l,d,w=148,h=124)), n, 148) for n,s,c,l,d in projects)

exp = [
 ("DigiHomeo","Founder & CEO","Oct 2025 – Present","/logos/digihomeo.png",None),
 ("SupportGrove","CTO","Jan 2026 – Present","/logos/projects/supportgrove.png",None),
 ("Uear Hearing Technology","CTO","Dec 2025 – Present","/logos/uear.svg",None),
 ("Zeeshan Textile","CTO","Jul 2023 – Aug 2026","/logos/zeesha-textile.svg",None),
 ("M.R. Consultants","Head of IT","Feb 2023 – Sep 2026","/logos/mrc.svg",None),
 ("Virtuans AI","Senior Software Architect","Aug 2025 – Mar 2026","/logos/virtuans.svg","/logos/virtuans-light.svg"),
 ("PowerHouse","Senior App Developer","May 2024 – Aug 2024","/logos/powerhouse.svg","/logos/powerhouse-light.svg"),
 ("IT Industry Academia Bridge","Master Trainer","May 2023 – Aug 2023","/logos/govt-pakistan.svg","/logos/govt-pakistan-light.svg"),
 ("DevNation","Technical Trainer","Aug 2021 – Nov 2022","/logos/devnation.svg",None),
 ("Bytrix Technologies","Senior Team Lead","May 2021 – Feb 2022","/logos/bytrix.svg","/logos/bytrix-light.svg"),
 ("Fozia Mother Care","IT Manager","Oct 2012 – Aug 2021","/logos/fozia.svg",None),
]
def hcard2(title, sub, path, dark, w=370, h=76, logo=40):
    body = logo_el(path, dark, 18, (h-logo)/2, logo)
    body += f'<text class="t" x="74" y="33" font-size="14" font-weight="600">{esc(title)}</text>'
    body += f'<text class="m" x="74" y="53" font-size="12">{esc(sub)}</text>'
    return svg(w, h, body, title)
exp_cards = [f'<img src="{write("e-"+str(i), hcard2(c, f"{r} · {d}", l, dk))}" alt="{esc(c)}: {esc(r)}" width="370" />' for i,(c,r,d,l,dk) in enumerate(exp)]
cv = hcard2("Full CV", "Every role, stack and result", "/logos/issuers/linkedin.jpg", None)
cv = cv.replace(re.search(r'<image[^>]*/>', cv).group(0), '<text class="a" x="38" y="48" text-anchor="middle" font-size="26" font-weight="700">→</text>')
exp_cards.append(f'<a href="https://sarwar.usama.dev/cv"><img src="{write("e-cv", cv)}" alt="Full CV" width="370" /></a>')
exp_html = '\n'.join(exp_cards)

featured = [
 ("Security Operations Analyst","Microsoft · Feb 2023","/logos/issuers/microsoft.svg","https://www.credly.com/badges/38dd314f-cbb7-465e-83c1-0ebd31131454/linked_in_profile"),
 ("Azure AI Essentials","Microsoft & LinkedIn · Dec 2026","/logos/issuers/microsoft.svg","https://www.linkedin.com/learning/certificates/3e0ff80c443b74a3b468b75b8765a3a084e41593a0a35c16095d03268e6c0725"),
 ("Azure Essentials","Microsoft & LinkedIn · Dec 2026","/logos/issuers/microsoft.svg","https://www.linkedin.com/learning/certificates/77f3ae928bad1d3ea6de80f3082a4d376230a655d50a43dada7af83f4ac015c9"),
 ("Career Essentials in Generative AI","Microsoft & LinkedIn · Dec 2026","/logos/issuers/microsoft.svg","https://www.linkedin.com/learning/certificates/092e53cec490750a616932ad01b03c5412a03a9d57f0b9cb769c7a6316489fc5"),
 ("Career Essentials in Project Management","Microsoft & LinkedIn · Dec 2026","/logos/issuers/microsoft.svg","https://www.linkedin.com/learning/certificates/daca4fdaee8ea535ff097dfa78a123dad58dabdb437cbec9b60a358224319e47"),
 ("Digital Marketing","Google · Dec 2020","/logos/issuers/google.svg","https://learndigital.withgoogle.com/link/1qsdpcedm9s"),
 ("Google Soft Skill Program","Google · Aug 2024","/logos/issuers/google.svg",None),
 ("Dart and Flutter","London App Brewery · Apr 2020","/logos/issuers/londonappbrewery.png",None),
 ("Pakistan Software Export Board","Government of Pakistan · Aug 2021","/logos/pitb.svg",None),
 ("LinkedIn Learning","31 courses in AI, cloud and management","/logos/issuers/linkedin.jpg","#linkedin-learning"),
]
cert_cards = []
for i,(t,s,l,u) in enumerate(featured):
    img = f'<img src="{write("c-"+str(i), hcard2(t, s, l, None))}" alt="{esc(t)}" width="370" />'
    cert_cards.append(f'<a href="{u}">{img}</a>' if u else img)
cert_html = '\n'.join(cert_cards)

src = open(os.path.join(USAMA_DEV, 'src', 'lib', 'certifications.ts')).read()
ll = re.findall(r'title: "([^"]+)", issuer: "LinkedIn", issued: "([^"]+)", id: "[^"]+", url: "([^"]+)"', src)
ll_rows = '\n'.join(f'| [{t}]({u}) | {d} |' for t,d,u in ll)

edu = [
 ("COMSATS University Islamabad",["BS Computer Science","CGPA 3.31 · 2017 – 2021"],"/logos/comsats-university-islamabad.png"),
 ("Students' Inn College",["F.Sc Pre-Engineering","Grade A · 2015 – 2017"],"/logos/siac.png"),
 ("Cadet College Skardu",["Matriculation, Science","Grade A+ · 2011 – 2014"],"/logos/cadet-college-skardu.png"),
]
edu_html = '\n'.join(f'<img src="{write("ed-"+str(i), vcard(n,ls,l,w=148,h=158))}" alt="{esc(n)}" width="148" />' for i,(n,ls,l) in enumerate(edu))

def badge(label, color, logo='', url=None):
    lab = label.replace('-','--').replace(' ','_')
    img = f'<img src="https://img.shields.io/badge/{lab}-{color}?style=flat-square{"&logo="+logo if logo else ""}&logoColor=white" alt="{label}" />'
    return f'<a href="{url}">{img}</a>' if url else img

social = ' '.join([badge("LinkedIn","0A66C2","linkedin","https://www.linkedin.com/in/UsamaSarwarPro/"), badge("X","000000","x","https://x.com/UsamaSarwarPro"), badge("YouTube","FF0000","youtube","https://www.youtube.com/@UsamaSarwar"), badge("Medium","000000","medium","https://usamasarwarpro.medium.com/"), badge("Email","EA4335","gmail","mailto:contact@usama.dev")])
ai = ' '.join([badge("MCP Servers","18181B","modelcontextprotocol"), badge("AI Agents","8E75B2","googlegemini"), badge("LangChain","1C3C3C","langchain"), badge("RAG","FF3621"), badge("Vertex AI","4285F4","googlecloud"), badge("Amazon Bedrock","232F3E"), badge("n8n","EA4B71","n8n"), badge("MedGemma","4285F4","google")])

md = f'''<div align="center">

<img src="https://usama.dev/assets/UsamaSarwar.png" width="112" alt="Usama Sarwar" />

# Usama Sarwar

**Software Engineer & Agentic AI Specialist**<br/>
Faisalabad, Pakistan · working with clients worldwide

<a href="https://sarwar.usama.dev"><img src="https://readme-typing-svg.demolab.com?font=Inter&weight=600&size=17&pause=1200&color=A855F7&center=true&vCenter=true&width=340&height=30&lines=I+build+AI+agents+that+work.;Flutter+apps+for+Android+and+iOS.;Next.js+platforms+and+CRMs.;MCP+servers+and+agent+skills." alt="What I build" /></a>

<a href="https://sarwar.usama.dev"><img src="https://img.shields.io/badge/Portfolio-A855F7?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Portfolio" /></a> <a href="https://sarwar.usama.dev/#appointment"><img src="https://img.shields.io/badge/Book_a_Call-18181B?style=for-the-badge&logo=googlecalendar&logoColor=white" alt="Book a call" /></a> <a href="https://sarwar.usama.dev/cv"><img src="https://img.shields.io/badge/CV-18181B?style=for-the-badge&logo=readthedocs&logoColor=white" alt="CV" /></a>

{social}

{stat_html}

</div>

## About

I design and ship AI agents, Flutter apps and Next.js platforms. Most of my work sits where software meets a real business: clinics, consultancies, manufacturers and logistics teams. I run [Usama Developers](https://usama.dev) and maintain open source Flutter packages on [pub.dev](https://pub.dev/publishers/usama.dev/packages).

## Featured Projects

<p align="center">
{proj_html}
</p>

<p align="center"><a href="https://usama.dev/projects"><b>See all case studies →</b></a></p>

## Experience

<p align="center">
{exp_html}
</p>

## Certifications

<p align="center">
{cert_html}
</p>

<details id="linkedin-learning">
<summary><b>LinkedIn Learning ({len(ll)} certificates)</b></summary>
<br/>

| Course | Issued |
| --- | --- |
{ll_rows}

</details>

## Education

<p align="center">
{edu_html}
</p>

## Tech Stack

<p align="center">
  <img src="https://skillicons.dev/icons?i=flutter,dart,python,js,ts,nextjs,react,nodejs,django,firebase,gcp,azure,aws,supabase,tailwind,wordpress,docker,git,figma&perline=10" alt="Tech stack" width="520" />
</p>

<p align="center">
{ai}
</p>

<details>
<summary><b>Honours and Highlights</b></summary>
<br/>

- Director Information Technology, COMSATS University Islamabad
- GDG Executive, Google Developer Groups on Campus
- Tech Speaker, Microsoft Local Hack Day and University of Agriculture Faisalabad
- Semester Topper, COMSATS University Islamabad
- Best Delegation Team, COMSATS Literary Society
- Winner, Islamic Calligraphic Art Exhibition, Sahiwal Arts Council
- Best Performance in Board Exams and Farewell Award, Students' Inn College
- Ex-Cadet, Cadet College Skardu

</details>

## GitHub Activity

<p align="center">
  <img src="https://ghchart.rshah.org/a855f7/UsamaSarwar" alt="Contribution chart" width="100%" />
</p>

<div align="center">

**Have a project in mind?** [Book a free call](https://sarwar.usama.dev/#appointment) or write to [contact@usama.dev](mailto:contact@usama.dev).

</div>
'''
open(os.path.join(HERE, '..', 'README.md'), 'w').write(md)
print('ok', len(os.listdir(OUT)), 'cards', sum(os.path.getsize(OUT+'/'+f) for f in os.listdir(OUT))//1024, 'KB')
