from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT
import sys
d=Document()
s=d.sections[0];s.page_width=Inches(8.27);s.page_height=Inches(11.69)
s.top_margin=s.bottom_margin=Inches(.75);s.left_margin=s.right_margin=Inches(.75)
for name in ['Normal','Heading 1','Heading 2','Title']:
 st=d.styles[name];st.font.name='Calibri';st.font.color.rgb=RGBColor.from_string('10374A' if name!='Normal' else '172638')
d.styles['Normal'].font.size=Pt(11)
d.styles['Normal'].paragraph_format.space_after=Pt(7)
s.footer.paragraphs[0].text='BYTE SHOP  /  CYBER SECURITY PRACTICAL'
def p(t):d.add_paragraph(t)
def link(label,path):
 para=d.add_paragraph();h=OxmlElement('w:hyperlink');h.set(qn('r:id'),para.part.relate_to('https://southernadd-cmyk.github.io/sqlinject/'+path,RT.HYPERLINK,is_external=True));r=OxmlElement('w:r');pr=OxmlElement('w:rPr');c=OxmlElement('w:color');c.set(qn('w:val'),'007F80');pr.append(c);u=OxmlElement('w:u');u.set(qn('w:val'),'single');pr.append(u);r.append(pr);t=OxmlElement('w:t');t.text=label;r.append(t);h.append(r);para._p.append(h)
def q(title,body,n=3):
 d.add_heading(title,2);p(body)
 for _ in range(n):
  r=d.add_paragraph().add_run('_'*80);r.font.size=Pt(9);r.font.color.rgb=RGBColor.from_string('A3B0B9');r._parent.paragraph_format.space_after=Pt(2)
def page(n,title):
 if n>1:d.add_page_break()
 p('PRACTICAL  /  %02d'%n);d.add_heading(title,0 if n==1 else 1)
page(1,'SQL injection')
p('Student worksheet • Byte Shop training environment')
p('Name: __________________________________    Date: __________________')
d.add_heading('Getting started',1)
link('Open Byte Shop','')
p('Work through the two challenge pages in order. The examples are already provided on the website. Use the Copy and Reset buttons as needed. Record what you observe and explain the results in your own words.')
p('Authorised practice only: this is a fictional, browser-local training site. Never enter real credentials or try these exercises on other websites without permission.')
d.add_heading('Part A | Blind SQL injection',1);link('Open the Blind SQL Injection Challenge','index_blind.html')
p('Follow the four numbered examples. Observe the response in the practice area. Do not assume that a successful login reveals a password.')
q('A1. Gain access and identify a user','Complete example 1. Record the response and explain why it does not establish that you know the user’s password.')
q('A2. Investigate a character','Complete example 2. Record the result. What does the response tell you about the fictional password?')
page(2,'Blind SQL injection (continued)')
q('A3. Investigate a character position','Complete example 3. Record the result and explain how this question differs from the previous one.',4)
q('A4. Investigate password length','Complete example 4. Record the response. What can and cannot be concluded about the password’s length?',4)
q('A5. Compare with parameterised mode','Enable Parameterised mode and repeat one supplied example. Compare the response and explain how separating SQL instructions from user input changes behaviour.',5)
q('Reflection','Why is this type of investigation described as blind? What information does the application reveal indirectly?',4)
page(3,'Part B | UNION-based SQL injection');link('Open the UNION-Based SQL Injection Challenge','index_tab.html')
p('Start with an ordinary product search. Follow the five examples in order. Record observations. The site uses SQLite with limited MySQL compatibility, not a real MySQL server.')
q('B1. Simple UNION example','Complete example 1. Describe how the results differ from an ordinary catalogue search.')
q('B2. Database compatibility','Complete example 2. What does the result show about the compatibility function? Why does it not prove a MySQL server is running?')
q('B3. Table information','Complete example 3. Describe the metadata displayed and why database metadata may be sensitive.')
page(4,'UNION challenge (continued)')
q('B4. Column information','Complete example 4 using the supplied training example. Explain the difference between a table name and a column name.')
q('B5. Fictional record information','Complete example 5. Describe the returned training records and explain why unintended access to records is a confidentiality risk.')
d.add_heading('Part C | Secure coding review',1)
q('C1. Parameterisation','Explain how bound parameters prevent input from being interpreted as SQL instructions.')
q('C2. Defence in depth','Explain how least privilege and generic error messages can reduce the consequences of a database vulnerability.')
p('Submission: include observations, explanations and selected screenshots. Do not submit real passwords or personal data.')
d.save(sys.argv[1])
