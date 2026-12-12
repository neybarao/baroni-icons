"""24-unit master paths. The body is closed; details can be open or closed."""
def box(l,t,r,b,k=3):
    return f'M{l+k} {t} H{r-k} Q{r} {t} {r} {t+k} V{b-k} Q{r} {b} {r-k} {b} H{l+k} Q{l} {b} {l} {b-k} V{t+k} Q{l} {t} {l+k} {t} Z'

def circle(x,y,r):
    return f'M{x-r} {y} a{r} {r} 0 1 0 {2*r} 0 a{r} {r} 0 1 0 {-2*r} 0 Z'

disc=circle(12,12,9)
card=box(3,5,21,19)
panel=box(3,3.5,21,20.5,4)
categories={
'Navigation':[
('home','house dashboard start homepage','M3.5 10.8 Q3.5 10 4.3 9.3 L10.6 3.9 Q12 2.7 13.4 3.9 L19.7 9.3 Q20.5 10 20.5 10.8 V18 Q20.5 21 17.5 21 H6.5 Q3.5 21 3.5 18 Z','M9.3 20 V15 Q9.3 13.6 10.7 13.6 H13.3 Q14.7 13.6 14.7 15 V20'),
('compass','direction explore discover',disc,'M15.8 8.2 L13.3 13.3 L8.2 15.8 L10.7 10.7 Z'),
('location','map pin marker place','M19.5 10 C19.5 15 14 19.8 12 21.3 C10 19.8 4.5 15 4.5 10 A7.5 7.5 0 1 1 19.5 10 Z',circle(12,10,2.5)),
('arrow-left','back previous return',disc,'M16 12 H8 M11.5 8.5 L8 12 L11.5 15.5'),
('arrow-right','forward next continue',disc,'M8 12 H16 M12.5 8.5 L16 12 L12.5 15.5'),
('grid','apps menu tiles layout',box(3,3,10,10,2)+box(14,3,21,10,2)+box(3,14,10,21,2),box(14,14,21,21,2))],
'Files':[
('folder','directory documents files','M3 7 Q3 4 6 4 H9 Q10 4 10.8 5 L12.5 7 H18 Q21 7 21 10 V17 Q21 20 18 20 H6 Q3 20 3 17 Z','M4 10.5 H20'),
('document','file text paper page','M5 5.5 Q5 3 7.5 3 H14 L19 8 V18.5 Q19 21 16.5 21 H7.5 Q5 21 5 18.5 Z','M13.5 5 V8.5 H17 M8.5 13 H15.5 M8.5 16.5 H13'),
('archive','storage box save',box(3,4,21,20),'M4 9 H20 M10 12.5 H14'),
('bookmark','favorite save reading marker','M5.5 6 Q5.5 3 8.5 3 H15.5 Q18.5 3 18.5 6 V20.5 L12 17 L5.5 20.5 Z','M9 7.5 H15'),
('clipboard','copy paste tasks checklist',box(4.5,4,19.5,21),'M9 5 V7 H15 V5 M8.5 12 H15.5 M8.5 15.5 H13'),
('book','reading manual guide','M5 6 Q5 3 8.5 3 H19 V20.5 H8.5 Q5 20.5 5 17 Z','M6 17 Q6.5 15.5 9 15.5 H18 M9 7 H15')],
'Communication':[
('mail','message email envelope',card,'M4.5 7 L10.5 11.5 Q12 12.6 13.5 11.5 L19.5 7'),
('chat','conversation message bubble comment','M3 7 Q3 4 6.5 4 H17.5 Q21 4 21 7.5 V14 Q21 17.5 17.5 17.5 H11 L6 21 V17.5 Q3 17.5 3 14 Z','M7.5 9 H16.5 M7.5 12.5 H13'),
('bell','notification alert reminder','M5 15 Q6.5 13.5 6.5 10 V9 A5.5 5.5 0 0 1 17.5 9 V10 Q17.5 13.5 19 15 Q21 17.5 18 17.5 H6 Q3 17.5 5 15 Z','M10 20 Q12 22 14 20'),
('profile','person user account avatar',disc,circle(12,9.5,2.6)+' M6.8 17 Q7.8 13.8 12 13.8 Q16.2 13.8 17.2 17'),
('at-sign','mention contact email',disc,circle(11,12,3.3)+' M14.3 9 V14 Q14.3 16 17 14'),
('inbox','incoming mail tray email','M3 13.5 L6 5 H18 L21 13.5 V17 Q21 20 18 20 H6 Q3 20 3 17 Z','M4.5 13 H8.5 L10.3 15 H13.7 L15.5 13 H19.5')],
'Media':[
('play','start media video',disc,'M10 8 L16 12 L10 16 Z'),
('pause','hold media playback',disc,'M9.5 8.5 V15.5 M14.5 8.5 V15.5'),
('stop','end media playback',disc,box(9,9,15,15,1)),
('image','photo picture landscape',panel,'M4.5 16 L9 11.5 L13.5 16 L16 13.5 L19.5 17 '+circle(15.5,8.5,.8)),
('camera','photography capture photo','M3 9 Q3 6.5 6 6.5 H8 L9.5 4 H14.5 L16 6.5 H18 Q21 6.5 21 9 V17 Q21 20 18 20 H6 Q3 20 3 17 Z',circle(12,12.8,3.4)),
('headphones','audio music headset listening','M3.5 13 V11 A8.5 8.5 0 0 1 20.5 11 V13 H17.5 V11 A5.5 5.5 0 0 0 6.5 11 V13 Z',box(3.5,12.5,7.5,20,1.6)+box(16.5,12.5,20.5,20,1.6))],
'Organization':[
('calendar','date agenda schedule',box(3.5,4.5,20.5,20.5),'M4.5 10 H19.5 M8 3 V6.5 M16 3 V6.5 M8 14 H10 M14 14 H16'),
('clock','hour time watch',disc,'M12 6.5 V12 L15.8 14'),
('check-circle','done complete success confirm checkmark',disc,'M7.8 12 L10.7 15 L16.3 9'),
('list','items tasks bullets checklist',panel,'M7 8.5 H8 M11.5 8.5 H17 M7 12 H8 M11.5 12 H17 M7 15.5 H8 M11.5 15.5 H15'),
('tag','label price category','M3.5 5.5 Q3.5 3.5 5.5 3.5 H12 L20.2 11.7 Q21.5 13 20.2 14.3 L14.3 20.2 Q13 21.5 11.7 20.2 L3.5 12 Z',circle(8,8,1)),
('briefcase','work project job business',box(3,7,21,20),'M8 6.8 V5 Q8 3.5 10 3.5 H14 Q16 3.5 16 5 V6.8 M4.5 12.5 H19.5 M11 15 H13')],
'System':[
('lock','password security padlock',box(4.5,10,19.5,20.5),'M8 10 V7 A4 4 0 0 1 16 7 V10 M12 14 V16.5'),
('shield','protection verified security','M12 2.8 Q15.5 5 20 5.5 V11 Q20 17.5 12 21.3 Q4 17.5 4 11 V5.5 Q8.5 5 12 2.8 Z','M8.5 11.8 L11 14.3 L15.8 9.5'),
('info','information help details',disc,'M12 11 V16 M12 7.5 V7.7'),
('warning','alert error caution attention','M10 4.5 Q12 1.2 14 4.5 L21 17.5 Q22.4 20.5 19 20.5 H5 Q1.6 20.5 3 17.5 Z','M12 8.7 V13 M12 16.5 V16.7'),
('battery','power energy charge',box(2.5,7,19,17,2),'M21.5 10 V14 M6.5 10.5 V13.5 M10 10.5 V13.5'),
('terminal','code console prompt command',panel,'M7 9 L10 12 L7 15 M13 15 H17')]
}

# Append batches so existing private-use code points keep their positions.
expansion = {
    'Transportation': [
        ('car','automobile vehicle drive road sedan','M3.5 13 L5.6 7 Q6.3 5.5 8 5.5 H16 Q17.7 5.5 18.4 7 L20.5 13 V17 Q20.5 19 18.5 19 H5.5 Q3.5 19 3.5 17 Z','M5 12 H19 M7 15.5 H8.5 M15.5 15.5 H17 M6.5 19 V21 M17.5 19 V21'),
        ('bus','public transit shuttle coach vehicle',box(4.5,3,19.5,19,3.5),'M5.5 7 H18.5 M5.5 12.5 H18.5 M8 15.5 H9 M15 15.5 H16 M7 19 V21 M17 19 V21'),
        ('train','rail railroad subway locomotive metro',box(5,3,19,18,3.3),'M6 7 H18 M6 12 H18 M9 15 H9.2 M14.8 15 H15 M8 18 L5.5 21 M16 18 L18.5 21'),
        ('plane','airplane flight aviation travel','M10.3 5.3 Q10.3 3 12 3 Q13.7 3 13.7 5.3 V9 L20.5 13 Q21.3 13.5 21 14.6 L20.7 15.5 L13.7 14.1 V17 L16 19 V20.5 L12 19.4 L8 20.5 V19 L10.3 17 V14.1 L3.3 15.5 L3 14.6 Q2.7 13.5 3.5 13 L10.3 9 Z','M12 6.5 V8'),
    ],
    'Food': [
        ('coffee','cup drink cafe espresso mug tea','M4 8 H16.5 V13 Q16.5 18 11.5 18 H9 Q4 18 4 13 Z','M16.5 9 H18.5 A2.5 2.5 0 0 1 18.5 14 H16.5 M3.5 21 H19 M8.5 3 V5 M12.5 3 V5'),
        ('burger','hamburger fast food sandwich meal','M4 9.5 Q4 4 12 4 Q20 4 20 9.5 Z '+box(4,15.5,20,20.5,2.4),'M3.5 12.5 H20.5 M9 7 H9.2 M14.7 7 H14.9'),
        ('pizza','slice cheese meal restaurant','M3.8 5.5 Q12 1.8 20.2 5.5 Q21 6.1 20.5 7.2 L13 20.2 Q12 21.8 11 20.2 L3.5 7.2 Q3 6.1 3.8 5.5 Z','M5 8.6 Q12 6 19 8.6 M10 11.5 H10.2 M13.6 14 H13.8'),
        ('ice-cream','dessert scoop cone sweets','M5.5 9.5 A6.5 6.5 0 0 1 18.5 9.5 Q18.5 12 16 12 H8 Q5.5 12 5.5 9.5 Z M8 12.8 H16 L13.05 20.2 Q12 22 10.95 20.2 Z','M8.8 8.5 Q9.4 6.6 11.3 6.4'),
    ],
    'Animals': [
        ('paw','pet animal footprint dog cat','M7 18 Q7 16.2 8.8 14.6 Q12 11.1 15.2 14.6 Q17 16.2 17 18 Q17 20.3 14.8 20.3 Q13.6 20.3 12 19.5 Q10.4 20.3 9.2 20.3 Q7 20.3 7 18 Z',circle(5.2,11,1.65)+circle(9.5,6.8,1.7)+circle(14.5,6.8,1.7)+circle(18.8,11,1.65)),
        ('cat','kitten feline pet whiskers','M4 7.2 V4.6 Q4 3.3 5.1 4 L9.1 6.8 Q12 6 14.9 6.8 L18.9 4 Q20 3.3 20 4.6 V12.5 Q20 19.5 12 19.5 Q4 19.5 4 12.5 Z','M8.2 11.8 H8.4 M15.6 11.8 H15.8 M11 14.4 L12 15.4 L13 14.4'),
        ('fish','aquatic sea ocean animal','M3.2 12 Q7.2 4.7 13.3 8 Q15 9 16.4 10.4 L20.8 7.7 V16.3 L16.4 13.6 Q15 15 13.3 16 Q7.2 19.3 3.2 12 Z','M8.6 11.7 H8.8'),
        ('rabbit','bunny hare pet ears','M6 10.5 Q4 4 6.3 3.1 Q8.8 2.2 10.4 9.2 Q12 8.9 13.6 9.2 Q15.2 2.2 17.7 3.1 Q20 4 18 10.5 Q20 12 20 15 Q20 20.5 12 20.5 Q4 20.5 4 15 Q4 12 6 10.5 Z','M8.7 14 H8.9 M15.1 14 H15.3 M11.1 16.9 H12.9'),
    ],
    'Text Formatting': [
        ('bold','typography font weight emphasis rich text','M6 3.5 H12.4 Q17.5 3.5 17.5 8 Q17.5 10.3 15.7 11.4 Q19 12.5 19 15.7 Q19 20.5 13.2 20.5 H6 Z','M9.3 7 H12.1 Q14.1 7 14.1 8.3 Q14.1 9.6 12.1 9.6 H9.3 M9.3 13.2 H12.8 Q15.3 13.2 15.3 15 Q15.3 16.8 12.8 16.8 H9.3'),
        ('italic','typography font slant emphasis rich text','M12.3 3.5 H19 V6 H16.3 L11.9 18 H14.8 V20.5 H5 V18 H8.2 L12.6 6 H9.8 V3.5 Z',''),
        ('underline','typography font emphasis rich text','M6 4 H8.8 V11.7 Q8.8 15 12 15 Q15.2 15 15.2 11.7 V4 H18 V11.7 Q18 17.5 12 17.5 Q6 17.5 6 11.7 Z','M5 21 H19'),
        ('align-left','alignment paragraph text typography layout',panel,'M7 7.5 H17 M7 10.5 H14 M7 13.5 H17 M7 16.5 H13'),
    ],
    'Media': [
        ('volume','speaker audio sound loud','M4 9 H7.5 L12.3 5 V19 L7.5 15 H4 Q3 15 3 14 V10 Q3 9 4 9 Z','M15.3 9 Q18.2 12 15.3 15 M18.4 6 Q24 12 18.4 18'),
        ('microphone','mic record voice sound audio',box(8.5,3,15.5,15.5,3.3),'M5.5 11.5 V12.5 A6.5 6.5 0 0 0 18.5 12.5 V11.5 M12 19 V21.5 M9 21.5 H15'),
        ('music-note','song track melody audio','M10 6 L20 3.5 V15.6 Q20 18 17 18 Q14.5 18 14.5 16 Q14.5 14 17.2 13.5 L17.2 8 L12.8 9 V18 Q12.8 20.5 9.8 20.5 Q7.1 20.5 7.1 18.4 Q7.1 16.3 10 15.9 Z',''),
        ('skip-next','player forward next track','M4.5 5.7 Q4.5 4.5 5.6 5.1 L15.5 11.1 Q17 12 15.5 12.9 L5.6 18.9 Q4.5 19.5 4.5 18.3 Z','M19.5 5.5 V18.5'),
    ],
    'Navigation': [
        ('arrow-up','direction north ascend move up',disc,'M12 16 V8 M8.5 11.5 L12 8 L15.5 11.5'),
        ('arrow-down','direction south descend move down',disc,'M12 8 V16 M8.5 12.5 L12 16 L15.5 12.5'),
        ('chevron-left','previous back collapse caret',disc,'M13.8 7.8 L9.5 12 L13.8 16.2'),
        ('chevron-right','next forward expand caret',disc,'M10.2 7.8 L14.5 12 L10.2 16.2'),
    ],
    'Devices': [
        ('smartphone','phone mobile device handset',box(6.5,2.8,17.5,21.2,2.8),'M10.5 6 H13.5 M11.3 17.8 H12.7'),
        ('tablet','touchscreen portable device ipad',box(4.4,3,19.6,21,3),'M11.4 17.9 H12.6'),
        ('monitor','desktop screen display computer',box(3,4,21,16.5,2.5),'M12 17 V21 M8 21 H16'),
        ('laptop','computer notebook portable screen',box(5,4,19,15.8,2.4)+box(2.8,17.6,21.2,20.7,1.4),'M10.6 18.7 H13.4'),
    ],
    'Design': [
        ('pen-tool','bezier vector anchor drawing nib','M4 20 L6 10.5 L15.2 5.2 L18.8 8.8 L13.5 18 Z '+box(16.5,3,21,7.5,1),'M4.5 19.5 L10 14 '+circle(11,13,1.3)),
        ('layers','stack layer group design','M3.5 8.5 L12 3.5 L20.5 8.5 L12 13.5 Z','M3.5 12.5 L12 17.5 L20.5 12.5 M3.5 16.5 L12 21.5 L20.5 16.5'),
        ('palette','color paint art swatches','M12 3 C7 3 3 6.8 3 12 C3 17 7.2 21 12 21 C14.5 21 15.6 19.3 14.5 17.6 C13.6 16.2 14.2 15 15.8 15 H17 C19.5 15 21 13.4 21 11 C21 6.4 16.9 3 12 3 Z','M7.5 11.5 H7.7 M10 7.7 H10.2 M14.1 7.3 H14.3 M17 10 H17.2'),
        ('crop','trim frame resize image bounds',box(7,7,17,17,1.5),'M7 3 V7 M3 7 H7 M17 17 H21 M17 17 V21'),
    ],
    'Code': [
        ('code','html markup development programming',panel,'M9 9 L6.2 12 L9 15 M15 9 L17.8 12 L15 15 M13.2 8.5 L10.8 15.5'),
        ('git-branch','version control repository source fork',circle(7.5,5.8,2.3)+circle(7.5,18.2,2.3)+circle(16.5,7.7,2.3),'M7.5 8.1 V15.9 M16.5 10 Q16.5 13.8 12.4 14 H8.2'),
        ('bug','debug issue insect report','M6.5 10 Q6.5 7 9 7 H15 Q17.5 7 17.5 10 V15 Q17.5 20 12 20 Q6.5 20 6.5 15 Z','M9.5 7 L8.2 4 M14.5 7 L15.8 4 M12 11 V19 M3.5 10 H6.5 M3.5 15 H6.5 M17.5 10 H20.5 M17.5 15 H20.5'),
        ('database','storage server sql data cylinder','M3.5 7 Q3.5 3.5 12 3.5 Q20.5 3.5 20.5 7 V17 Q20.5 20.5 12 20.5 Q3.5 20.5 3.5 17 Z','M4 7.5 Q5 10.2 12 10.2 Q19 10.2 20 7.5 M4 12.5 Q5 15.2 12 15.2 Q19 15.2 20 12.5'),
    ],
    'Lifestyle': [
        ('dumbbell','gym exercise workout strength fitness',box(3,7,7,17,1.8)+box(17,7,21,17,1.8),'M7 12 H17 M2 10 V14 M22 10 V14'),
        ('shopping-bag','shop store purchase retail','M6 8 H18 Q19.5 8 19.7 9.7 L20.6 17.8 Q20.9 21 17.8 21 H6.2 Q3.1 21 3.4 17.8 L4.3 9.7 Q4.5 8 6 8 Z','M8.5 11 V6.5 A3.5 3.5 0 0 1 15.5 6.5 V11'),
        ('gift','present celebration birthday surprise',box(4,8.5,20,20.5,2.5),'M5 13 H19 M12 9 V20 M12 8.5 C4 9 4.5 3 7.5 3.8 Q10.2 4.4 12 8.5 C20 9 19.5 3 16.5 3.8 Q13.8 4.4 12 8.5'),
        ('plant','houseplant garden nature leaf','M7 14 H17 L15.7 20 Q15.4 21 14.2 21 H9.8 Q8.6 21 8.3 20 Z M12 11 Q10.8 4 18.8 3.7 Q19 10.5 12 11 Z','M12 14 V11 Q7 10.8 5.3 6 Q10.6 5.4 12 11'),
    ],
    'Social': [
        ('heart','like love favorite reaction','M12 20 Q10.7 19.6 6.3 15.2 Q3 12 3 9.1 Q3 4.8 7.2 4.8 Q10 4.8 12 7.2 Q14 4.8 16.8 4.8 Q21 4.8 21 9.1 Q21 12 17.7 15.2 Q13.3 19.6 12 20 Z','M6.7 9.6 Q7.2 8.3 8.6 8.2'),
        ('share','send forward share network nodes',circle(5.5,12,2.4)+circle(17.8,5.7,2.4)+circle(17.8,18.3,2.4),'M7.8 10.9 L15.5 6.8 M7.8 13.1 L15.5 17.2'),
        ('users','people group community team friends',circle(9.2,8,3.2)+' M3.8 17.8 Q3.8 13.6 9.2 13.6 Q14.6 13.6 14.6 17.8 Q14.6 20 12.3 20 H6.1 Q3.8 20 3.8 17.8 Z','M15.8 5.2 A2.8 2.8 0 0 1 15.8 10.8 M17.4 13.3 Q20.8 14 20.8 17.3 Q20.8 19.1 18.6 19.4'),
        ('star','favorite rating review featured','M11 4.4 Q12 2.6 13 4.4 L15 8.5 L19.7 9.2 Q21.5 9.6 20.1 11 L16.7 14.4 L17.4 19 Q17.6 20.8 16 20 L12 17.8 L8 20 Q6.4 20.8 6.6 19 L7.3 14.4 L3.9 11 Q2.5 9.6 4.3 9.2 L9 8.5 Z',''),
    ],
}

# Three-column glyphs keep extensions recognizable in the shared 24-unit canvas.
extension_glyphs = {
    'A': ('010','101','111','101','101'),
    'B': ('110','101','110','101','110'),
    'C': ('011','100','100','100','011'),
    'D': ('110','101','101','101','110'),
    'E': ('111','100','110','100','111'),
    'F': ('111','100','110','100','100'),
    'G': ('011','100','101','101','011'),
    'H': ('101','101','111','101','101'),
    'I': ('111','010','010','010','111'),
    'J': ('001','001','001','101','010'),
    'K': ('101','101','110','101','101'),
    'L': ('100','100','100','100','111'),
    'M': ('101','111','111','101','101'),
    'N': ('110','101','101','101','101'),
    'O': ('111','101','101','101','111'),
    'P': ('110','101','110','100','100'),
    'Q': ('111','101','101','110','011'),
    'R': ('110','101','110','101','101'),
    'S': ('011','100','010','001','110'),
    'T': ('111','010','010','010','010'),
    'U': ('101','101','101','101','111'),
    'V': ('101','101','101','101','010'),
    'W': ('101','101','111','111','101'),
    'X': ('101','101','010','101','101'),
    'Y': ('101','101','010','010','010'),
    'Z': ('111','001','010','100','111'),
    '2': ('110','001','010','100','111'),
    '3': ('110','001','010','001','110'),
    '4': ('101','101','111','001','001'),
    '7': ('111','001','010','010','010'),
}

format_groups = {
    'image photo': 'jpg jpeg png gif webp avif heic tiff bmp ico raw dng',
    'vector design': 'svg ai eps fig psd indd xcf',
    'document text': 'pdf txt rtf doc docx odt md epub',
    'spreadsheet data': 'xls xlsx csv tsv ods',
    'presentation slides': 'ppt pptx odp key',
    'audio sound': 'mp3 wav flac aac m4a ogg opus aiff',
    'video movie': 'mp4 mov avi mkv webm m4v wmv',
    'code programming': 'html css js jsx ts tsx py java rb php sql sh',
    'configuration structured data': 'json xml yaml yml toml ini',
    'archive compressed': 'zip rar 7z tar gz bz2 xz',
    'font typography': 'ttf otf woff woff2',
    '3d model': 'obj stl fbx gltf glb 3mf',
    'installer executable': 'exe msi apk dmg iso',
}
file_body = 'M3 5.5 Q3 3 5.5 3 H14.4 L21 9.6 V18.5 Q21 21 18.5 21 H5.5 Q3 21 3 18.5 Z'
file_fold = 'M14 4 V7.5 Q14 10 16.5 10 H20'
file_labels = {}

def extension_path(extension):
    columns = len(extension) * 4 - 1
    unit = min(1.2, 14 / columns)
    start = (24 - columns * unit) / 2
    path = []
    for letter_index, letter in enumerate(extension.upper()):
        for row_index, row in enumerate(extension_glyphs[letter]):
            for column_index, value in enumerate(row):
                if value == '1':
                    x = start + (letter_index * 4 + column_index) * unit
                    y = 15 - (2.5 - row_index) * unit
                    path.append(f'M{x:.3f} {y:.3f}h{unit:.3f}v{unit:.3f}h{-unit:.3f}Z')
    return ''.join(path)

expansion['File Formats'] = []
for keywords, extensions in format_groups.items():
    for extension in extensions.split():
        name = f'file-{extension}'
        file_labels[name] = extension_path(extension)
        expansion['File Formats'].append((name, f'{extension} .{extension} extension {keywords}', file_body, file_fold))
