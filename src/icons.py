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

# Later batches are separate so that even additions to existing categories append glyphs.
second_batch = {
    'Navigation': [
        ('chevron-up','caret collapse direction expand',disc,'M7.8 13.8 L12 9.5 L16.2 13.8'),
        ('chevron-down','caret dropdown expand disclose',disc,'M7.8 10.2 L12 14.5 L16.2 10.2'),
        ('external-link','open new tab outbound redirect',box(3.5,6.5,17.5,20.5,3),'M11 13 L20.5 3.5 M15.5 3.5 H20.5 V8.5'),
        ('menu','hamburger navigation sidebar',panel,'M7 8 H17 M7 12 H17 M7 16 H17'),
    ],
    'Files': [
        ('folder-open','directory browse files','M5 18 L7.5 10 H20.5 Q21.5 10 21 11.5 L18.5 18.5 Q18 20 16.5 20 H6 Q4.3 20 5 18 Z','M4.8 19.5 Q3 19 3 17 V7 Q3 4 6 4 H9 L12 7 H17 Q19 7 19 10'),
        ('download','save export transfer file',box(3,16,21,21,2),'M12 3 V14 M8 10 L12 14 L16 10'),
        ('upload','import submit transfer file',box(3,16,21,21,2),'M12 14 V3 M8 7 L12 3 L16 7'),
        ('duplicate','copy clone document array',box(3,3,16,16,2.5),'M9 21 H17.5 Q21 21 21 17.5 V8.5'),
    ],
    'Communication': [
        ('phone-call','telephone contact dial receiver','M5 4.5 L6.5 3.5 Q7.5 3 8.2 4 L10.2 7.2 Q10.7 8 10 8.7 L8.7 10 Q10.5 13.8 14.1 15.3 L15.6 13.8 Q16.2 13.2 17 13.7 L20.2 15.7 Q21 16.2 20.7 17.3 L19.9 19 Q19.2 20.7 17 20.5 C10 20 4 14 3.5 7.5 Q3.2 5.6 5 4.5 Z','M14 4 Q19 4.8 20 10 M14.1 7.6 Q16.1 8 16.5 10'),
        ('paper-plane','send message direct telegram','M3.8 10.8 L19.5 3.8 Q21 3.1 20.6 4.7 L17 20 Q16.7 21.3 15.7 20.3 L10.8 15.1 L4 12.8 Q2.5 12.2 3.8 10.8 Z','M11 14.5 L17 8'),
        ('quote','quotation testimonial comment',panel,'M9.5 9 Q7 9 7 12 V14 H9.6 V11.5 H7.6 M16 9 Q13.5 9 13.5 12 V14 H16.1 V11.5 H14.1'),
        ('video-call','meeting conference webcam',box(3,6,15,18,3),'M15 10 L20 7.5 Q21 7 21 8.5 V15.5 Q21 17 20 16.5 L15 14'),
    ],
    'Media': [
        ('film','movie cinema frame strip',box(3,4,21,20,2.5),'M8 5 V19 M16 5 V19 M4 9 H7 M4 15 H7 M17 9 H20 M17 15 H20'),
        ('record','capture recording player',disc,circle(12,12,3.5)),
        ('volume-off','mute audio quiet sound','M4 9 H7.5 L12.3 5 V19 L7.5 15 H4 Q3 15 3 14 V10 Q3 9 4 9 Z','M16 10 L20 14 M20 10 L16 14'),
        ('captions','subtitles closed accessibility video',card,'M10 9.5 H8.5 Q7 9.5 7 12 Q7 14.5 8.5 14.5 H10 M17 9.5 H15.5 Q14 9.5 14 12 Q14 14.5 15.5 14.5 H17'),
    ],
    'Organization': [
        ('checklist','tasks todo completion tick',box(4.5,3,19.5,21,3),'M7.5 8 L8.6 9.1 L10 7.5 M12.5 8.5 H16 M7.5 14 L8.6 15.1 L10 13.5 M12.5 14.5 H16'),
        ('calendar-add','schedule appointment new event',box(3.5,4.5,20.5,20.5),'M4.5 10 H19.5 M8 3 V6.5 M16 3 V6.5 M12 12.5 V17.5 M9.5 15 H14.5'),
        ('alarm','reminder timer wake clock',circle(12,13,7),'M4 5 L7 3 M20 5 L17 3 M12 9 V13 L15 14.5 M6 19 L5 21 M18 19 L19 21'),
        ('filter','sort funnel refine results','M4 4.5 H20 Q21 4.5 20.5 5.7 L14.5 13 V18 L9.5 20 V13 L3.5 5.7 Q3 4.5 4 4.5 Z','M7 7.5 H17'),
    ],
    'System': [
        ('settings','preferences gear configuration','M5 7 L7 5 L9 5.5 L10 3.5 H14 L15 5.5 L17 5 L19 7 L18.5 9 L20.5 10 V14 L18.5 15 L19 17 L17 19 L15 18.5 L14 20.5 H10 L9 18.5 L7 19 L5 17 L5.5 15 L3.5 14 V10 L5.5 9 Z',circle(12,12,3.1)),
        ('wifi','wireless network connection signal',circle(12,19,.65), 'M3 8 Q12 1 21 8 M6.5 11.8 Q12 7.2 17.5 11.8 M9.5 15.4 Q12 13 14.5 15.4'),
        ('power','turn on off shutdown standby',disc,'M12 6.8 V11.5 M8.5 9 A4.7 4.7 0 1 0 15.5 9'),
        ('refresh','reload update sync rotate',disc,'M16.5 10 A4.8 4.8 0 1 0 16.4 14 M16.5 6.8 V10.3 H13.1'),
    ],
    'Transportation': [
        ('bicycle','bike cycle pedal commute',circle(6.5,16,3.5)+circle(17.5,16,3.5),'M6.5 16 L10 9 L13.5 16 H6.5 M13.5 16 L16 7 H18.5 M8 9 H12 M17.5 16 L16 7'),
        ('truck','lorry delivery cargo freight',box(3,5.5,14,17,2)+box(14,9.5,21,17,2),'M15 10 V13 H20 '+circle(7,19,1.55)+circle(17.5,19,1.55)),
        ('boat','ship sailboat water ferry','M3.5 16 H20.5 L18.4 20 H5.6 Z M12 3.5 V14 H5.5 Z','M14.5 6.5 L19 14 H14.5'),
        ('traffic-light','signal road red green control',box(7,2.8,17,21.2,3.5),circle(12,7,1.25)+circle(12,12,1.25)+circle(12,17,1.25)),
    ],
    'Food': [
        ('apple','fruit produce snack','M12 8 C8 4.8 3.5 7.2 3.5 12.5 C3.5 17.2 6.4 21 9 21 Q10.5 21 12 20 Q13.5 21 15 21 C17.6 21 20.5 17.2 20.5 12.5 C20.5 7.2 16 4.8 12 8 Z','M12 7 Q11.6 2.5 16.8 3.2 Q16.3 6.3 12 6.7'),
        ('cupcake','muffin dessert frosting sweet','M5 12 Q3 10 5.2 8.5 Q4.8 6 8.5 6 Q9 3 12 3 Q15 3 15.5 6 Q19.2 6 18.8 8.5 Q21 10 19 12 Z M6 14 H18 L16.5 21 H7.5 Z','M10 16 L10.6 19 M14 16 L13.4 19'),
        ('fork-knife','cutlery restaurant utensils meal','M14.8 13 Q14.8 6.4 19 3.5 V20.5 H16.5 V13 Z','M5 4 V9 Q5 11 8 11 Q11 11 11 9 V4 M8 4 V20.5'),
        ('bottle','drink water flask beverage','M9.5 3 H14.5 V7 L17 10 V18 Q17 21 14 21 H10 Q7 21 7 18 V10 L9.5 7 Z','M9.5 6 H14.5 M8 12 H16 M8 16 H16'),
    ],
    'Animals': [
        ('dog','puppy canine pet face','M6.5 7 Q6.5 4 12 4 Q17.5 4 17.5 7 V16 Q17.5 20 12 20 Q6.5 20 6.5 16 Z','M6.5 6 Q2 6 2.8 13 Q3.2 15 6.5 13 M17.5 6 Q22 6 21.2 13 Q20.8 15 17.5 13 M9 11 H9.1 M14.9 11 H15 M10.5 14 H13.5 L12 15.5 Z'),
        ('bird','avian wildlife wing flight','M3.5 15 L7 12 Q8 11 9 9 Q11 5 15 5 Q18.3 5 19 8.5 L21 9.5 L18.8 11 Q18 18 11 18 H5 Z','M11 12 Q13 14 15.5 12.5 M15.5 8.5 H15.7'),
        ('turtle','shell reptile wildlife','M4 15 Q4 8 11 8 Q18 8 18 15 Z',circle(20,12.5,1.45)+' M6.5 15 V18 M13.5 15 V18 M3 13 L4 15 M11 9 V14'),
        ('butterfly','insect wings nature wildlife','M12 10 C8 3 3 4 3 8 Q3 12 7.5 13 Q4.8 15 6 17.8 Q9.5 21 12 14 C14.5 21 18 17.8 18 17.8 Q19.2 15 16.5 13 Q21 12 21 8 C21 4 16 3 12 10 Z','M12 8 V15 M12 8 L10 5 M12 8 L14 5'),
    ],
    'Text Formatting': [
        ('strikethrough','strike delete typography rich text',panel,'M15 8.3 Q14 7 12 7 Q8 7 9 10 L10 10.5 M13 13.5 Q16 14.5 14.5 16 Q12.5 18.2 9 15.8 M6 12 H18'),
        ('align-center','alignment paragraph text typography layout',panel,'M7 7.5 H17 M9 10.5 H15 M7 13.5 H17 M9 16.5 H15'),
        ('align-right','alignment paragraph text typography layout',panel,'M7 7.5 H17 M10 10.5 H17 M7 13.5 H17 M11 16.5 H17'),
        ('ordered-list','numbered steps text formatting',panel,'M7 8 L8 7.5 V10 M7 13.5 Q9 12.2 9 14 L7 16.5 H9 M12 8.5 H17 M12 15 H17'),
    ],
    'Devices': [
        ('watch','smartwatch wearable wrist time',box(6,6,18,18,3.2),'M8.5 6 L9 3 H15 L15.5 6 M8.5 18 L9 21 H15 L15.5 18 M12 9 V12 L14 13'),
        ('keyboard','typing input peripheral',box(3,6,21,18,2.5),'M7 10 H7.2 M10.3 10 H10.5 M13.5 10 H13.7 M17 10 H17.2 M7 14 H7.2 M10 14 H14 M17 14 H17.2'),
        ('mouse','pointer clicking input peripheral',box(6,3,18,21,5.5),'M12 6.5 V10'),
        ('gamepad','controller game console joystick','M8 5.5 H16 Q19 5.5 20 9 L21 15 Q21.7 19 18.5 19 Q17 19 15 16 H9 Q7 19 5.5 19 Q2.3 19 3 15 L4 9 Q5 5.5 8 5.5 Z','M6.5 10.5 H10.5 M8.5 8.5 V12.5 M15.5 10 H15.7 M17.5 12 H17.7'),
    ],
    'Design': [
        ('eyedropper','sample pick color pipette',box(13.5,3,21,9.5,2),'M14 7 L5 16 L4 20 L8 19 L17 10 M7 14 L10 17'),
        ('frame','artboard layout grid reference',panel,'M9 6.5 L7 17.5 M16.5 6.5 L14.5 17.5 M6.5 9.5 H17.5 M6.5 14.5 H17.5'),
        ('ruler','measure dimension length','M3.8 15.5 L15.5 3.8 Q16.3 3 17.1 3.8 L20.2 6.9 Q21 7.7 20.2 8.5 L8.5 20.2 Q7.7 21 6.9 20.2 L3.8 17.1 Q3 16.3 3.8 15.5 Z','M7 13 L9 15 M10 10 L12 12 M13 7 L15 9'),
        ('contrast','brightness tone half circle',disc,'M12 4 V20 M15 8 Q20 12 15 16'),
    ],
    'Code': [
        ('braces','curly brackets syntax development',panel,'M9.5 7 H9 Q7.5 7 7.5 8.5 V10 Q7.5 12 6 12 Q7.5 12 7.5 14 V15.5 Q7.5 17 9 17 H9.5 M14.5 7 H15 Q16.5 7 16.5 8.5 V10 Q16.5 12 18 12 Q16.5 12 16.5 14 V15.5 Q16.5 17 15 17 H14.5'),
        ('git-commit','revision checkpoint source history',circle(12,12,4),'M3 12 H8 M16 12 H21'),
        ('server','hosting rack infrastructure backend',box(3.5,4,20.5,10,2)+box(3.5,14,20.5,20,2),'M7 7 H7.2 M17 7 H17.2 M7 17 H7.2 M17 17 H17.2'),
        ('package','dependency module bundle code box','M12 3 L20 7.5 V16.5 L12 21 L4 16.5 V7.5 Z','M4.5 8 L12 12 L19.5 8 M12 12 V20 M8 5.3 L16 9.7 V13'),
    ],
    'Lifestyle': [
        ('tent','camping outdoors shelter adventure','M3.5 18.5 L11 5 Q12 3.3 13 5 L20.5 18.5 Q21.4 20 19.5 20 H4.5 Q2.6 20 3.5 18.5 Z','M8.3 19.5 L12 12.5 L15.7 19.5'),
        ('umbrella','weather rain cover outdoors','M3 12 A9 8 0 0 1 21 12 H3 Z','M12 3 V4 M12 12 V18.5 A2.5 2.5 0 0 0 17 18.5'),
        ('suitcase','travel luggage bag vacation',box(3.5,6.5,20.5,20,2.8),'M9 6.5 V4 H15 V6.5 M8 7.5 V19 M16 7.5 V19'),
        ('sun','weather daylight summer light',circle(12,12,4.5),'M12 2.5 V4.8 M12 19.2 V21.5 M2.5 12 H4.8 M19.2 12 H21.5 M5.3 5.3 L7 7 M17 17 L18.7 18.7 M5.3 18.7 L7 17 M17 7 L18.7 5.3'),
    ],
    'Social': [
        ('person-add','add user follow friend invite',circle(9,7.4,3.3)+' M3.5 18.5 Q3.5 13 9 13 Q14.5 13 14.5 18.5 Q14.5 20 12.5 20 H5.5 Q3.5 20 3.5 18.5 Z','M18 9 V15 M15 12 H21'),
        ('thumbs-up','like approval positive reaction','M7.5 10 H10 L12.2 5 Q13 3.6 14.5 4.5 Q15.5 5 15.2 7 L14.8 10 H18.8 Q21 10 20.6 12.2 L19.7 17.5 Q19.3 20 17 20 H11 Q8 20 7.5 18 Z '+box(3.5,10,7.5,20,1.6),''),
        ('smile','emoji happy face reaction',disc,'M8.5 9.5 H8.7 M15.3 9.5 H15.5 M8 13.4 Q12 18 16 13.4'),
        ('repost','resend share again social arrows',panel,'M7 11 V9 Q7 7.5 8.5 7.5 H16 M13.8 5.4 L16 7.5 L13.8 9.6 M17 13 V15 Q17 16.5 15.5 16.5 H8 M10.2 14.4 L8 16.5 L10.2 18.6'),
    ],
    'File Formats': [],
}

for extension, keywords in {
    'jxl': 'jpeg xl image', 'jp2': 'jpeg 2000 image',
    'cdr': 'coreldraw vector design', 'psb': 'photoshop large document design',
    'ase': 'adobe swatch exchange color design', '3ds': '3d studio model',
    'blend': 'blender 3d model', 'vcf': 'vcard contact address book',
}.items():
    name = f'file-{extension}'
    file_labels[name] = extension_path(extension)
    second_batch['File Formats'].append((name, f'{extension} .{extension} extension {keywords}', file_body, file_fold))

# Third batch: essential interface actions. Glyphs that Material draws bare sit in
# the shared disc, matching the existing arrows, chevrons, and status icons.
lens = circle(10.5,10.5,6.5)
eye = 'M2.5 12 Q7 5 12 5 Q17 5 21.5 12 Q17 19 12 19 Q7 19 2.5 12 Z'
third_batch = {
    'Navigation': [
        ('search','find magnifier lookup query explore',lens,'M15.3 15.3 L20.5 20.5'),
        ('zoom-in','magnify enlarge plus scale search',lens,'M15.3 15.3 L20.5 20.5 M8 10.5 H13 M10.5 8 V13'),
        ('zoom-out','reduce shrink minus scale search',lens,'M15.3 15.3 L20.5 20.5 M8 10.5 H13'),
        ('more-vertical','kebab overflow options menu dots',disc,'M12 7.6 V7.8 M12 11.9 V12.1 M12 16.2 V16.4'),
        ('more-horizontal','ellipsis overflow options menu dots',disc,'M7.6 12 H7.8 M11.9 12 H12.1 M16.2 12 H16.4'),
        ('fullscreen','expand maximize enlarge view',box(8.5,8.5,15.5,15.5,1.5),'M3.5 8 V5 Q3.5 3.5 5 3.5 H8 M16 3.5 H19 Q20.5 3.5 20.5 5 V8 M20.5 16 V19 Q20.5 20.5 19 20.5 H16 M8 20.5 H5 Q3.5 20.5 3.5 19 V16'),
        ('fullscreen-exit','collapse minimize shrink view',box(10,10,14,14,1),'M3.5 7.5 H6 Q7.5 7.5 7.5 6 V3.5 M16.5 3.5 V6 Q16.5 7.5 18 7.5 H20.5 M20.5 16.5 H18 Q16.5 16.5 16.5 18 V20.5 M7.5 20.5 V18 Q7.5 16.5 6 16.5 H3.5'),
    ],
    'System': [
        ('close','cancel dismiss exit clear x',disc,'M9 9 L15 15 M15 9 L9 15'),
        ('add','plus new create insert',disc,'M12 7.8 V16.2 M7.8 12 H16.2'),
        ('remove','minus subtract less collapse',disc,'M7.8 12 H16.2'),
        ('block','prohibited forbidden ban disabled not allowed',disc,'M5.6 5.6 L18.4 18.4'),
        ('help','question support faq information',disc,'M9.6 9.6 Q9.6 7.2 12 7.2 Q14.4 7.2 14.4 9.4 Q14.4 11 12 12 V13.4 M12 16.5 V16.7'),
        ('error','alert problem failure exclamation',disc,'M12 7.5 V13 M12 16.4 V16.6'),
        ('visibility','show eye view visible preview',eye,circle(12,12,3)),
        ('visibility-off','hide eye hidden invisible private',eye,circle(12,12,3)+' M4.5 4.5 L19.5 19.5'),
        ('lock-open','unlock unlocked padlock access security',box(4.5,10,19.5,20.5),'M8 10 V7 A4 4 0 0 1 15.8 5.6 M12 14 V16.5'),
        ('key','password access credential unlock security',circle(7.5,16.5,4.5),circle(7.5,16.5,1.6)+' M10.7 13.3 L19.5 4.5 M15.5 8.5 L18 11 M18 6 L20.5 8.5'),
        ('login','sign in enter entry arrow door',box(12.5,3.5,20.5,20.5,3),'M3.5 12 H10.5 M7.5 9 L10.5 12 L7.5 15 M15.6 12 H15.8'),
        ('logout','sign out exit leave arrow door',box(3.5,3.5,11.5,20.5,3),'M13.5 12 H20.5 M17.5 9 L20.5 12 L17.5 15 M8.2 12 H8.4'),
    ],
    'Organization': [
        ('edit','pencil write modify change compose','M4 20 L4.8 16 L15.5 5.3 Q16.8 4 18.1 5.3 L18.7 5.9 Q20 7.2 18.7 8.5 L8 19.2 Z','M13.3 7.5 L16.5 10.7'),
        ('delete','trash bin remove discard garbage','M6 9 H18 L17.2 18.8 Q17 21 14.8 21 H9.2 Q7 21 6.8 18.8 Z','M3.5 6.5 H20.5 M9.5 6.5 V5 Q9.5 3.5 11 3.5 H13 Q14.5 3.5 14.5 5 V6.5 M10 12 V17.5 M14 12 V17.5'),
        ('sort','order arrange rank descending list',panel,'M7 8 H17 M7 12 H14 M7 16 H11'),
        ('pin','push pin thumbtack attach keep sticky','M8.5 3.5 H15.5 L14.6 9 L17.5 12.5 V14.5 H6.5 V12.5 L9.4 9 Z','M12 14.5 V21'),
        ('flag','report mark milestone priority banner','M7 5 Q10 3 13.5 5 Q16.5 6.8 20 5 V13.5 Q16.5 15.3 13.5 13.5 Q10 11.5 7 13.5 Z','M4.5 3.5 V21'),
    ],
    'Files': [
        ('save','floppy disk store keep',  'M3.5 6 Q3.5 3.5 6 3.5 H16 L20.5 8 V18 Q20.5 20.5 18 20.5 H6 Q3.5 20.5 3.5 18 Z','M8 4.5 V7.5 H14.5 V4.5 M7.5 19.5 V14.5 Q7.5 13.5 8.5 13.5 H15.5 Q16.5 13.5 16.5 14.5 V19.5'),
        ('attach','paperclip attachment clip file',box(7.5,3,16.5,21,4.5),'M10.5 7 V15.5 A1.5 1.5 0 0 0 13.5 15.5 V9.5'),
        ('print','printer paper document output',box(3,8,21,17,2.5),'M7 8 V4.5 Q7 3.5 8 3.5 H16 Q17 3.5 17 4.5 V8 M7.5 14 H16.5 V20.5 H7.5 Z M17.3 11 H17.5'),
    ],
    'Text Formatting': [
        ('undo','revert back history step',disc,'M8 10.5 H14 A3.5 3.5 0 0 1 14 17.5 H11 M10.8 7.7 L8 10.5 L10.8 13.3'),
        ('redo','repeat forward history step',disc,'M16 10.5 H10 A3.5 3.5 0 0 0 10 17.5 H13 M13.2 7.7 L16 10.5 L13.2 13.3'),
        ('link','url hyperlink chain connect',box(2.5,8.5,11,15.5,3.5)+box(13,8.5,21.5,15.5,3.5),'M8 12 H16'),
    ],
}

# Fourth batch: form controls and fine-grained arrows.
check_frame = box(3.5,3.5,20.5,20.5,4)
grip_dots = lambda xs, ys: ' '.join(f'M{x} {y} H{x+.2}' for x in xs for y in ys)
fourth_batch = {
    'System': [
        ('checkbox','check box checked selected tick form',check_frame,'M7.8 12.3 L10.8 15.2 L16.2 9.2'),
        ('checkbox-blank','check box unchecked empty form',check_frame,''),
        ('checkbox-indeterminate','check box partial mixed form',check_frame,'M7.8 12 H16.2'),
        ('radio','radio button unchecked option form',disc,''),
        ('radio-checked','radio button selected option form',disc,circle(12,12,1.6)+' M12 12 H12.1'),
        ('toggle-on','switch enabled on active',box(2.5,6.5,21.5,17.5,5.5),circle(16,12,2.4)),
        ('toggle-off','switch disabled off inactive',box(2.5,6.5,21.5,17.5,5.5),circle(8,12,2.4)),
        ('sync','synchronize update cloud arrows cycle',disc,'M7.6 11 A4.6 4.6 0 0 1 16 9.2 M16.4 6.6 V9.6 H13.4 M16.4 13 A4.6 4.6 0 0 1 8 14.8 M7.6 17.4 V14.4 H10.6'),
        ('history','recent past time rewind log',circle(13,12,7.5),'M13 8.5 V12 L15.5 13.8 M2.8 9.6 L5.4 12.4 L8 10'),
    ],
    'Social': [
        ('star-half','rating half review partial','M12 3.5 Q11.5 3.5 11 4.4 L9 8.5 L4.3 9.2 Q2.5 9.6 3.9 11 L7.3 14.4 L6.6 19 Q6.4 20.8 8 20 L12 17.8 Z','M13.0 4.4 h.2 M14.0 6.5 h.2 M15.0 8.5 h.2 M17.4 8.8 h.2 M19.7 9.2 h.2 M20.1 11.0 h.2 M18.4 12.7 h.2 M16.7 14.4 h.2 M17.0 16.7 h.2 M17.4 19.0 h.2 M16.6 20.3 h.2 M14.0 18.9 h.2'),
    ],
    'Navigation': [
        ('caret-down','dropdown triangle expand select','M6.5 9.5 H17.5 L12 15.5 Z',''),
        ('caret-up','triangle collapse sort ascending','M6.5 14.5 H17.5 L12 8.5 Z',''),
        ('first-page','start beginning previous skip',disc,'M14.6 8 L10.6 12 L14.6 16 M8.4 8 V16'),
        ('last-page','end final next skip',disc,'M9.4 8 L13.4 12 L9.4 16 M15.6 8 V16'),
        ('unfold-more','expand chevrons up down',disc,'M8.6 10 L12 6.8 L15.4 10 M8.6 14 L12 17.2 L15.4 14'),
        ('unfold-less','collapse chevrons inward',disc,'M8.6 6.8 L12 10 L15.4 6.8 M8.6 17.2 L12 14 L15.4 17.2'),
        ('chevrons-left','double rewind back first',disc,'M11.5 8 L7.5 12 L11.5 16 M16 8 L12 12 L16 16'),
        ('chevrons-right','double forward next skip',disc,'M8 8 L12 12 L8 16 M12.5 8 L16.5 12 L12.5 16'),
        ('arrow-up-right','diagonal north east outward',disc,'M8.8 15.2 L15.2 8.8 M10 8.8 H15.2 V14'),
        ('arrow-up-left','diagonal north west',disc,'M15.2 15.2 L8.8 8.8 M8.8 14 V8.8 H14'),
        ('arrow-down-right','diagonal south east',disc,'M8.8 8.8 L15.2 15.2 M15.2 10 V15.2 H10'),
        ('arrow-down-left','diagonal south west inward',disc,'M15.2 8.8 L8.8 15.2 M8.8 10 V15.2 H14'),
        ('corner-down-right','subdirectory indent reply arrow',disc,'M8.5 7 V11.8 Q8.5 14 10.7 14 H16.5 M13.7 11.2 L16.5 14 L13.7 16.8'),
        ('swap-horizontal','exchange switch transfer arrows',disc,'M7.5 9.3 H16.5 M14 6.8 L16.5 9.3 L14 11.8 M16.5 14.7 H7.5 M10 12.2 L7.5 14.7 L10 17.2'),
        ('swap-vertical','exchange switch reorder arrows',disc,'M9.3 16.5 V7.5 M6.8 10 L9.3 7.5 L11.8 10 M14.7 7.5 V16.5 M12.2 14 L14.7 16.5 L17.2 14'),
        ('move','drag pan open with arrows reposition',circle(12,12,2.5),'M12 3 V8 M12 16 V21 M3 12 H8 M16 12 H21 M9.8 5.2 L12 3 L14.2 5.2 M9.8 18.8 L12 21 L14.2 18.8 M5.2 9.8 L3 12 L5.2 14.2 M18.8 9.8 L21 12 L18.8 14.2'),
        ('grip-vertical','drag handle indicator reorder dots',box(7,3,17,21,5),grip_dots([9.9,13.9],[8,12,16])),
        ('grip-horizontal','drag handle reorder dots',box(3,7,21,17,5),grip_dots([7.9,11.9,15.9],[10,14])),
        ('menu-open','sidebar drawer collapse navigation',panel,'M6.5 8 H13 M6.5 12 H11 M6.5 16 H13 M17.5 9.5 L15 12 L17.5 14.5'),
        ('enter','return keyboard key submit',card,'M16.5 8.5 V11 Q16.5 13 14.5 13 H8 M10.5 10.5 L8 13 L10.5 15.5'),
        ('tab','browser window page tabs',box(3,4.5,21,19.5,3),'M3.8 9 H20.2 M11 5 V9'),
    ],
}

# Fifth batch: communication and notifications.
person = circle(9,7.4,3.3)+' M3.5 18.5 Q3.5 13 9 13 Q14.5 13 14.5 18.5 Q14.5 20 12.5 20 H5.5 Q3.5 20 3.5 18.5 Z'
bubble = 'M3 7 Q3 4 6.5 4 H17.5 Q21 4 21 7.5 V14 Q21 17.5 17.5 17.5 H11 L6 21 V17.5 Q3 17.5 3 14 Z'
bell_body = 'M5 15 Q6.5 13.5 6.5 10 V9 A5.5 5.5 0 0 1 17.5 9 V10 Q17.5 13.5 19 15 Q21 17.5 18 17.5 H6 Q3 17.5 5 15 Z'
handset = 'M5 4.5 L6.5 3.5 Q7.5 3 8.2 4 L10.2 7.2 Q10.7 8 10 8.7 L8.7 10 Q10.5 13.8 14.1 15.3 L15.6 13.8 Q16.2 13.2 17 13.7 L20.2 15.7 Q21 16.2 20.7 17.3 L19.9 19 Q19.2 20.7 17 20.5 C10 20 4 14 3.5 7.5 Q3.2 5.6 5 4.5 Z'
fifth_batch = {
    'Communication': [
        ('reply','respond answer message arrow',disc,'M10 8 L6.6 11.4 L10 14.8 M7 11.4 H13.4 Q17.4 11.4 17.4 15.4 V16.4'),
        ('reply-all','respond everyone group message arrow',disc,'M9.6 8 L6.2 11.4 L9.6 14.8 M13 8 L9.6 11.4 L13 14.8 M10.2 11.4 H14 Q17.8 11.4 17.8 15.4 V16.4'),
        ('forward','send on share message arrow',disc,'M14 8 L17.4 11.4 L14 14.8 M17 11.4 H10.6 Q6.6 11.4 6.6 15.4 V16.4'),
        ('chats','forum conversation discussion bubbles','M3 6.5 Q3 4 5.5 4 H13.5 Q16 4 16 6.5 V11 Q16 13.5 13.5 13.5 H8.5 L5 16.5 V13.5 Q3 13.5 3 11 Z','M18.5 8 Q21 8 21 10.5 V15 Q21 17.5 18.5 17.5 V20.5 L15 17.5 H11.5 Q9.8 17.5 9.2 16.2'),
        ('message-dots','sms text typing chat bubble',bubble,'M8 10.7 H8.2 M11.9 10.7 H12.1 M15.8 10.7 H16'),
        ('chat-alert','announcement feedback report bubble important',bubble,'M12 7.3 V11 M12 14 V14.2'),
        ('contacts','address book phonebook people directory',box(5,3,19.5,21,2.5),'M3.5 7.5 H6.5 M3.5 12 H6.5 M3.5 16.5 H6.5 '+circle(12.5,10,2)+' M9 16.5 Q9.5 14 12.5 14 Q15.5 14 16 16.5'),
        ('phone-hangup','call end decline telephone','M2.8 14.5 Q2.5 12.6 4 11.5 Q7.5 9 12 9 Q16.5 9 20 11.5 Q21.5 12.6 21.2 14.5 L21 15.5 Q20.7 16.8 19.4 16.6 L16.6 16.1 Q15.5 15.9 15.4 14.8 L15.2 13 Q12 12 8.8 13 L8.6 14.8 Q8.5 15.9 7.4 16.1 L4.6 16.6 Q3.3 16.8 3 15.5 Z',''),
        ('phone-missed','missed call telephone unanswered',handset,'M14 4.5 L17 7.5 L20.5 4 M14 7 V4.5 H16.5'),
        ('dialpad','keypad numbers dial telephone',panel,'M8 7.5 H8.2 M11.9 7.5 H12.1 M15.8 7.5 H16 M8 11 H8.2 M11.9 11 H12.1 M15.8 11 H16 M8 14.5 H8.2 M11.9 14.5 H12.1 M15.8 14.5 H16 M11.9 18 H12.1'),
        ('voicemail','voice message recording answering machine',circle(7,12.5,3.5)+circle(17,12.5,3.5),'M7 16 H17'),
        ('qr-code','scan code barcode link matrix',box(3,3,10,10,2)+box(14,3,21,10,2)+box(3,14,10,21,2),'M6.4 6.4 H6.6 M17.4 6.4 H17.6 M6.4 17.4 H6.6 M14 14 H17 V17 M20.5 14 V14.2 M14 20.5 H20.5 V17.5'),
        ('scan-qr','qr code scanner camera read',box(7,7,11,11,1)+box(13,7,17,11,1)+box(7,13,11,17,1),'M3.5 8 V5 Q3.5 3.5 5 3.5 H8 M16 3.5 H19 Q20.5 3.5 20.5 5 V8 M20.5 16 V19 Q20.5 20.5 19 20.5 H16 M8 20.5 H5 Q3.5 20.5 3.5 19 V16 M13.6 13.6 H16.4 V16.4'),
        ('rss','feed subscribe news blog syndication',panel,'M7.5 7.5 A9 9 0 0 1 16.5 16.5 M7.5 11.5 A5 5 0 0 1 12.5 16.5 M8 16 H8.2'),
        ('bell-ring','notification active ringing alert',bell_body,'M10 20 Q12 22 14 20 M2.6 7.6 Q3.1 5.1 5 3.5 M21.4 7.6 Q20.9 5.1 19 3.5'),
        ('bell-off','mute notifications silent disabled',bell_body,'M10 20 Q12 22 14 20 M3.5 3.5 L20.5 20.5'),
        ('mail-open','read email envelope opened drafts','M3 10 L10.6 4.4 Q12 3.4 13.4 4.4 L21 10 V18 Q21 21 18 21 H6 Q3 21 3 18 Z','M3.8 10.5 L10.5 15 Q12 16 13.5 15 L20.2 10.5'),
        ('mail-off','unsubscribe email blocked no mail',card,'M4.5 7 L10.5 11.5 Q12 12.6 13.5 11.5 L19.5 7 M3.5 3.5 L20.5 20.5'),
        ('megaphone','campaign announce broadcast loudspeaker marketing','M3.5 9.5 Q3.5 8.5 4.5 8.5 H8 L17 4 Q18.5 3.3 18.5 5 V19 Q18.5 20.7 17 20 L8 15.5 H4.5 Q3.5 15.5 3.5 14.5 Z','M8 8.5 V15.5 M8 15.5 L9.5 20.5 M21 10 V14'),
        ('translate','language localization multilingual words',box(3,3,13,13,2.5),'M5.5 6.5 H10.5 M8 5.2 V6.5 M10 6.5 Q9 10 5.8 11 M7.5 8.8 Q8.5 10.3 10.5 11 M13.5 21 L17 12.5 L20.5 21 M14.7 18 H19.3'),
    ],
    'Social': [
        ('person-remove','remove user unfollow delete member',person,'M15 12 H21'),
        ('person-search','find user lookup member directory',person,circle(18,9,2.3)+' M19.7 10.7 L21.2 12.2'),
        ('users-add','add group invite team members',circle(8,8,3)+' M2.8 18 Q2.8 13.5 8 13.5 Q13.2 13.5 13.2 18 Q13.2 20 11 20 H5 Q2.8 20 2.8 18 Z','M13.6 5.3 A2.8 2.8 0 0 1 13.6 10.7 M18.5 13.5 V19.5 M15.5 16.5 H21.5'),
        ('team','groups people community organization',circle(12,7.5,2.8)+' M7 18.5 Q7 13.5 12 13.5 Q17 13.5 17 18.5 Q17 20 15.5 20 H8.5 Q7 20 7 18.5 Z','M6.2 6.2 A2.3 2.3 0 0 0 6.2 10.8 M17.8 6.2 A2.3 2.3 0 0 1 17.8 10.8 M4.8 13.2 Q2.5 13.8 2.5 16.8 Q2.5 18.6 4.5 18.8 M19.2 13.2 Q21.5 13.8 21.5 16.8 Q21.5 18.6 19.5 18.8'),
        ('support','agent customer service helpdesk headset',circle(12,9.5,3.4)+' M5.5 19 Q5.5 15 12 15 Q18.5 15 18.5 19 Q18.5 20.5 17 20.5 H7 Q5.5 20.5 5.5 19 Z','M7 10.5 V9 A5 5 0 0 1 17 9 V10.5 M17 10.5 Q17 13 14 13.3 H12.8'),
        ('share-up','ios share export send upload',box(4.5,9.5,19.5,20.5,2.5),'M12 3 V14 M8.5 6.5 L12 3 L15.5 6.5'),
    ],
}

# Sixth batch: charting, design alignment, and device controls.
sixth_batch = {
    'Design': [
        ('bar-chart', 'analytics data columns statistics comparison',
         box(3.5,13,7,21,1)+box(10.25,8.5,13.75,21,1)+box(17,3.5,20.5,21,1), ''),
        ('pie-chart', 'analytics data proportions segment breakdown',
         'M10.5 3.8 A8.5 8.5 0 1 0 20.2 13.5 H10.5 Z M14 3.8 A7.5 7.5 0 0 1 20.2 10 H14 Z', ''),
        ('line-chart', 'analytics data trend graph time series', panel,
         'M7 15.5 L10.4 10.7 L13.5 13.1 L17 8.5'),
        ('scatter-plot', 'analytics data correlation distribution points', panel,
         'M7.2 15.8 H7.4 M11.7 15 H11.9 M9.8 10.2 H10 M15.9 10.8 H16.1 M14.2 7.8 H14.4 M16.9 14.5 H17.1'),
        ('area-chart', 'analytics data trend filled graph volume',
         'M3.5 15.5 L8.3 9.5 L12.5 12.5 L19 5.5 Q20.5 4 20.5 6 V18 Q20.5 20.5 18 20.5 H6 Q3.5 20.5 3.5 18 Z',
         'M4.5 17.5 H19.5'),
        ('paint-roller', 'format paint style transfer decorator tool', box(3,3.5,18,9.5,2),
         'M18 6.5 H19.5 Q21 6.5 21 8 V10.5 Q21 12 19.5 12 H13.5 Q12 12 12 13.5 V15 M12 16 V21'),
        ('align-top', 'vertical alignment top edge objects layout',
         box(6,7,10,20.5,1.3)+box(14,7,18,15.5,1.3), 'M3.5 3.2 H20.5'),
        ('align-middle', 'vertical alignment center objects layout',
         box(6,3.5,10,20.5,1.3)+box(14,7.5,18,16.5,1.3),
         'M2.7 12 H6 M10 12 H14 M18 12 H21.3'),
    ],
    'Devices': [
        ('bluetooth', 'wireless pairing connection peripheral', disc,
         'M8.3 8.5 L16 15.5 L12 18.5 V5.5 L16 8.5 L8.3 15.5'),
        ('sd-card', 'removable storage memory card flash camera',
         'M7 3 H16.5 Q19 3 19 5.5 V18.5 Q19 21 16.5 21 H7.5 Q5 21 5 18.5 V7 Z',
         'M9.5 7 V11 M13.5 6.5 V11 M8.5 16.5 H15.5'),
        ('router', 'wifi access point network modem internet', box(3,12,21,20.5,2.5),
         'M6.5 12 V5 M17.5 12 V5 M7.7 16.3 H7.9 M11.9 16.3 H12.1 M16.1 16.3 H16.3'),
        ('speaker', 'loudspeaker stereo sound output audio', box(6,3,18,21,2.8),
         circle(12,14.6,2.7)+' M11.9 7.4 H12.1'),
        ('headset', 'headphones microphone call gaming boom',
         box(3.5,11,7.5,17.5,1.5)+box(16.5,11,20.5,17.5,1.5),
         'M5.5 11 V10 A6.5 6.5 0 0 1 18.5 10 V11 M18.5 17.5 Q18.5 20.5 15 20.5 H12.5'),
        ('usb', 'universal serial bus plug connector peripheral', disc,
         'M12 6.3 V18 M10 8.3 L12 6.3 L14 8.3 M7.7 11 V12.5 L12 15 M16.3 10 V12 L12 14.5'),
        ('television', 'tv broadcast display screen aerial',
         box(3,8.5,21,20.5,2.5), 'M8 3.5 L12 7 L16 3.5 M16.8 13 H17 M16.8 16 H17 M7 12 H13 V17 H7 Z'),
        ('dark-mode', 'appearance theme night moon',
         'M18.9 16.3 A8.8 8.8 0 1 1 9.3 3.6 A8.1 8.1 0 0 0 18.9 16.3 Z', ''),
    ],
}

# Seventh batch: commonly exchanged file formats.
seventh_batch = {'File Formats': []}
for extension, keywords in {
    'srt': 'subrip subtitles captions video',
    'vtt': 'webvtt subtitles closed captions video',
    'ics': 'icalendar calendar event invitation schedule',
    'eml': 'email message mail export',
    'go': 'golang source code programming',
    'rs': 'rust source code programming',
    'kt': 'kotlin source code programming android',
    'vue': 'vue component single file javascript frontend',
    'wasm': 'webassembly binary portable compiled code',
    'deb': 'debian ubuntu linux installer package',
    'rpm': 'red hat fedora linux package installer',
    'midi': 'music instrument digital interface sequence audio',
}.items():
    name = f'file-{extension}'
    file_labels[name] = extension_path(extension)
    seventh_batch['File Formats'].append((name, f'{extension} .{extension} extension {keywords}', file_body, file_fold))


# Media players, queues, recording, and output.
media_batch = {
    'Media': [
        ('fast-forward', 'player seek ahead playback double arrow', disc,
         'M6.2 8.5 L10.8 12 L6.2 15.5 Z M13.1 8.5 L17.7 12 L13.1 15.5 Z'),
        ('fast-rewind', 'player seek back playback double arrow fast backward', disc,
         'M17.8 8.5 L13.2 12 L17.8 15.5 Z M10.9 8.5 L6.3 12 L10.9 15.5 Z'),
        ('skip-previous', 'player backward restart preceding track',
         'M19.5 5.7 Q19.5 4.5 18.4 5.1 L8.5 11.1 Q7 12 8.5 12.9 L18.4 18.9 Q19.5 19.5 19.5 18.3 Z',
         'M4.5 5.5 V18.5'),
        ('replay', 'player restart play again circular arrow', disc,
         'M8.2 8.8 A5 5 0 1 1 7.5 14.4 M8 5.9 V9.6 H11.7'),
        ('shuffle', 'player random playback mixed order crossing arrows', disc,
         'M6.8 8.5 H8 Q9.3 8.5 10.5 10 M6.8 15.5 H8 Q9.4 15.5 10.7 13.9 L13.3 10.1 Q14.6 8.5 16 8.5 H17.2 M15.4 6.8 L17.2 8.5 L15.4 10.2 '
         'M13.5 14 Q14.7 15.5 16 15.5 H17.2 M15.4 13.8 L17.2 15.5 L15.4 17.2'),
        ('repeat-one', 'player loop single track song replay', disc,
         'M7 11 V10.5 A2.6 2.6 0 0 1 9.6 7.9 H16.6 M14.9 6.2 L16.6 7.9 L14.9 9.6 '
         'M17 13 V13.5 A2.6 2.6 0 0 1 14.4 16.1 H7.4 M9.1 14.4 L7.4 16.1 L9.1 17.8 M11 11.4 L12.4 10.7 V14'),
        ('playlist-add', 'music queue songs create tracks list plus', panel,
         'M7 8 H17 M7 12 H12 M7 16 H10 M15.5 12.5 V17.5 M13 15 H18'),
        ('playlist-play', 'music queue songs start tracks list', panel,
         'M7 8 H17 M7 12 H11 M7 16 H11 M14 11.5 L18 14.5 L14 17.5 Z'),
        ('queue-music', 'songs track list playlist music note', panel,
         'M7 8 H17 M7 12 H11 M7 16 H10 M17 11 V15.3 Q17 17 15.2 17 Q13.8 17 13.8 15.9 Q13.8 14.9 15.3 14.7 H17'),
        ('album', 'vinyl record disc music cd release', circle(12,12,8.8),
         circle(12,12,2)+' M6.8 11 A5.3 5.3 0 0 1 10.7 6.8 M17.2 13 A5.3 5.3 0 0 1 13.3 17.2'),
        ('radio-broadcast', 'fm am tuner transmission antenna receiver station',
         box(3,9,21,20.5,2.8), 'M5.5 9 L17.5 3.5 '+circle(8.3,14.8,2.2)+' M13.5 13 H17.7 M13.5 16.6 H17.7'),
        ('equalizer', 'sound audio mixer graphic levels balance eq', panel,
         'M8 11.5 V15.5 M12 7 V17 M16 9 V14.5'),
        ('videocam-off', 'video camera disabled meeting privacy camera off', box(3,6,15,18,3),
         'M15 10 L20 7.5 Q21 7 21 8.5 V15.5 Q21 17 20 16.5 L15 14 M3.5 3.5 L20.5 20.5'),
        ('mic-off', 'microphone mute audio privacy voice disabled', box(8.5,3,15.5,15.5,3.3),
         'M5.5 11.5 V12.5 A6.5 6.5 0 0 0 18.5 12.5 V11.5 M12 19 V21.5 M9 21.5 H15 M3.5 3.5 L20.5 20.5'),
        ('volume-down', 'quieter lower audio speaker sound',
         'M4 9 H7.5 L12.3 5 V19 L7.5 15 H4 Q3 15 3 14 V10 Q3 9 4 9 Z',
         'M16 8.5 A4.8 4.8 0 0 1 16 15.5'),
        ('speed', 'playback rate tempo speedometer gauge',
         'M3.5 13.3 A8.5 8.5 0 0 1 20.5 13.3 Q20.5 15.8 19 18.5 H5 Q3.5 15.8 3.5 13.3 Z',
         'M12 13.8 L15.2 9.7 M7.5 12 V12.2 M17 13.2 H17.2'),
        ('picture-in-picture', 'pip floating window inset miniplayer overlay',
         box(3,4.5,21,19.5,2.8), 'M11.5 11.5 H17.5 V15.8 H11.5 Z M6.5 8.2 H10'),
        ('cast', 'wireless screen streaming tv chromecast', box(3,4.5,21,19.5,2.8),
         'M6.5 9.5 A8 8 0 0 1 13.8 16 M6.5 12.7 A4.8 4.8 0 0 1 10.6 16 M6.7 16 H6.9'),
        ('airplay', 'apple external display output mirror stream',
         'M7.5 17.5 H5.8 Q3.5 17.5 3.5 15.2 V6.8 Q3.5 4.5 5.8 4.5 H18.2 Q20.5 4.5 20.5 6.8 V15.2 Q20.5 17.5 18.2 17.5 H16.5 L12 12.3 Z',
         'M9.2 20.5 L12 17.1 L14.8 20.5 Z'),
        ('library-music', 'music collection songs albums media library',
         box(7.5,3,20.5,17,2.5),
         'M4 7.5 V17.5 Q4 20.5 7 20.5 H16.5 M15 7 V11 Q15 12.8 13.4 12.8 Q12 12.8 12 11.8 Q12 10.7 13.4 10.5 H15 M15 7 L17 7.8'),
        ('hd', 'high definition video quality resolution', card,
         'M6.4 9 V15 M10 9 V15 M6.4 12 H10 M13.8 9 H15.2 A3 3 0 0 1 15.2 15 H13.8 Z'),
        ('slow-motion-video', 'slo mo high frame rate playback time video', circle(12,12,8.8),
         'M13 8.5 L17.5 12 L13 15.5 Z M8.7 9 V9.2 M8.7 11.9 V12.1 M8.7 14.8 V15'),
        ('podcasts', 'podcast audio broadcast episodes signal talk', disc,
         'M10.8 10 A1.2 1.2 0 1 0 13.2 10 A1.2 1.2 0 1 0 10.8 10 M12 14 V17 '
         'M8.5 6.7 A5 5 0 0 0 8 13.4 M15.5 6.7 A5 5 0 0 1 16 13.4'),
        ('lyrics', 'song text sing along music words karaoke',
         'M3 6.5 Q3 4.5 5 4.5 H19 Q21 4.5 21 6.5 V15.5 Q21 17.5 19 17.5 H10 L6 20.5 V17.5 H5 Q3 17.5 3 15.5 Z',
         'M6.5 9 H10 M6.5 13 H10 M15 8 V12.1 Q15 14 13.6 14 Q12.5 14 12.5 13 Q12.5 12 13.8 11.8 H15 M15 8 L17.5 8.9'),
        ('music-off', 'music note muted song disabled quiet',
         'M10 6 L20 3.5 V15.6 Q20 18 17 18 Q14.5 18 14.5 16 Q14.5 14 17.2 13.5 L17.2 8 L12.8 9 V18 Q12.8 20.5 9.8 20.5 Q7.1 20.5 7.1 18.4 Q7.1 16.3 10 15.9 Z',
         'M3.5 3.5 L20.5 20.5'),
    ],
}


# Paragraph, typography, and document editing controls.
editor_batch = {
    'Text Formatting': [
        ('bulleted-list', 'unordered list typography bullet points paragraph', panel,
         'M7 8 H7.2 M7 12 H7.2 M7 16 H7.2 M10.5 8 H17 M10.5 12 H17 M10.5 16 H17'),
        ('align-justify', 'alignment justify paragraph full width typography', panel,
         'M7 7.5 H17 M7 10.5 H17 M7 13.5 H17 M7 16.5 H17'),
        ('indent-increase', 'move paragraph right next tab indentation', panel,
         'M7 7.5 H17 M7 16.5 H17 M6.8 10.1 L9 12 L6.8 13.9 M12 10.5 H17 M12 13.5 H17'),
        ('indent-decrease', 'move paragraph left previous tab outdent indentation', panel,
         'M7 7.5 H17 M7 16.5 H17 M9 10.1 L6.8 12 L9 13.9 M12 10.5 H17 M12 13.5 H17'),
        ('line-spacing', 'leading line height paragraph typography vertical distance', panel,
         'M8.5 8 V16 M6.6 9.8 L8.5 7.9 L10.4 9.8 M6.6 14.2 L8.5 16.1 L10.4 14.2 M13.5 8 H17.8 M13.5 12 H17.8 M13.5 16 H17.8'),
        ('text-fields', 'text input typography font field lettering', panel,
         'M6.5 8 H12.9 M9.7 8 V16 M13.3 11.5 H17.6 M15.45 11.5 V16'),
        ('title', 'heading headline h editor formatting text', panel,
         'M8.5 7.5 V16.5 M15.5 7.5 V16.5 M8.5 12 H15.5'),
        ('font-size', 'format size text typography type scale lettering', panel,
         'M6.2 16 L8.45 10.5 L10.7 16 M7.1 14.2 H9.8 M12.6 16 L15.4 7.5 L18.2 16 M13.4 13.6 H17.4'),
        ('clear-formatting', 'remove text style reset formatting eraser', panel,
         'M6.8 8 H13.8 M10.3 8 L8.8 14 M14 12.5 L18 16.5 M18 12.5 L14 16.5'),
        ('text-color', 'font color foreground type formatting', panel,
         'M8.6 12.5 L12 6.6 L15.4 12.5 M10 10.5 H14 M7 16.8 H17'),
        ('highlight', 'marker text background annotation color',
         'M8.4 13.3 L15.8 4.7 Q16.8 3.5 18 4.5 L20 6.2 Q21.1 7.2 20.2 8.4 L12.7 17.1 L8 17.4 Z',
         'M13.8 7.2 L18 10.9 M8 17.4 L5.1 20.5 M3.5 20.5 H9.5'),
        ('subscript', 'lower baseline small character formula x two', panel,
         'M6.4 8.3 L11.2 13.5 M11.2 8.3 L6.4 13.5 M14.4 13.5 Q15.2 12.1 16.8 12.8 Q18.4 13.7 16.2 15.5 L14.6 16.8 H17.6'),
        ('superscript', 'raise baseline small character power exponent x squared', panel,
         'M6.4 10.5 L11.2 15.7 M11.2 10.5 L6.4 15.7 M14.4 8.5 Q15.2 7.1 16.8 7.8 Q18.4 8.7 16.2 10.5 L14.6 11.8 H17.6'),
        ('wrap-text', 'line wrap flow soft break paragraph word wrapping', panel,
         'M7 7.5 H17 M7 11 H14.4 Q17 11 17 13.3 Q17 15.5 14.4 15.5 H11.2 M13 13.7 L11.2 15.5 L13 17.3 M7 15.5 H7.5'),
        ('horizontal-rule', 'horizontal line separator divider break text', panel,
         'M6.5 12 H17.5'),
        ('table', 'table chart tabular spreadsheet columns rows data', box(3,4.5,21,19.5,2.7),
         'M3.8 9.5 H20.2 M3.8 14.5 H20.2 M9 5.3 V18.7 M15 5.3 V18.7'),
        ('functions', 'math formula sum sigma spreadsheet total', panel,
         'M16 7.4 H8 L12.5 12 L8 16.6 H16'),
        ('notes', 'notepad memo writing lined note document', box(4.5,3,19.5,21,2.7),
         'M8 7.5 H16 M8 12 H16 M8 16.5 H13'),
    ],
    'Design': [
        ('align-bottom', 'vertical alignment bottom edge objects layout',
         box(6,3.5,10,17,1.3)+box(14,8.5,18,17,1.3), 'M3.5 20.8 H20.5'),
        ('align-objects-left', 'horizontal align left edge objects layout design',
         box(7,6,20.5,10,1.3)+box(7,14,15.5,18,1.3), 'M3.2 3.5 V20.5'),
    ],
    'Communication': [
        ('comment-add', 'add comment annotation feedback new chat bubble', bubble,
         'M12 7.2 V14.2 M8.5 10.7 H15.5'),
    ],
}


cloud_body = (
    'M7.4 18.8 A4.5 4.5 0 0 1 6.4 9.9 A5.7 5.7 0 0 1 17.3 9.1 '
    'A4.9 4.9 0 0 1 16.7 18.8 Z'
)
folder_body = (
    'M3 7 Q3 4.5 5.5 4.5 H9 L11.5 7 H18.5 Q21 7 21 9.5 V17 '
    'Q21 19.5 18.5 19.5 H5.5 Q3 19.5 3 17 Z'
)
note_body = 'M5 5.5 Q5 3 7.5 3 H17 Q19.5 3 19.5 5.5 V15.5 L14 21 H7.5 Q5 21 5 18.5 Z'
note_fold = 'M14 20.5 V17.5 Q14 15.5 16 15.5 H19'
files_batch = {
    'Files': [
        ('cloud', 'online remote storage hosted files', cloud_body, ''),
        ('cloud-upload', 'upload online backup send cloud storage', cloud_body,
         'M12 16 V10.2 M9.2 13 L12 10.2 L14.8 13'),
        ('cloud-download', 'retrieve online backup download cloud storage', cloud_body,
         'M12 10.2 V16 M9.2 13.2 L12 16 L14.8 13.2'),
        ('cloud-done', 'cloud check verified backed up successful', cloud_body,
         'M8.5 13 L11.2 15.7 L15.5 11.2'),
        ('cloud-off', 'cloud offline unavailable disabled storage', cloud_body,
         'M3.5 3.5 L20.5 20.5'),
        ('cloud-sync', 'cloud synchronize remote refresh backup', cloud_body,
         'M8.4 12.7 Q9 10.5 11.6 10.5 H15.3 M13.5 8.7 L15.3 10.5 L13.5 12.3 '
         'M15.6 13.6 Q15 15.8 12.4 15.8 H8.7 M10.5 14 L8.7 15.8 L10.5 17.6'),
        ('folder-add', 'new folder create directory plus', folder_body,
         'M12 9.5 V16.5 M8.5 13 H15.5'),
        ('folder-shared', 'shared folder users directory access team', folder_body,
         circle(12,10.8,1.4)+' M8.5 16.5 Q9.6 14 12 14 Q14.4 14 15.5 16.5'),
        ('folder-copy', 'duplicate folder directory stack',
         'M7 6 Q7 3.5 9.5 3.5 H12.5 L14.5 5.7 H18.5 Q21 5.7 21 8.2 V14.8 Q21 17.3 18.5 17.3 H9.5 Q7 17.3 7 14.8 Z',
         'M3.5 8.5 V17.5 Q3.5 20.5 6.5 20.5 H17.5'),
        ('folder-delete', 'remove directory folder trash cross', folder_body,
         'M9.5 10.5 L14.5 15.5 M14.5 10.5 L9.5 15.5'),
        ('note-add', 'create document note new file plus', note_body,
         note_fold+' M11.6 7 V13 M8.6 10 H14.6'),
        ('file-upload', 'upload file document send import arrow', file_body,
         file_fold+' M12 17 V10.5 M9 13.5 L12 10.5 L15 13.5'),
        ('file-open', 'open document view launch external file arrow', file_body,
         file_fold+' M9.5 16 L14.5 11 M11.2 11 H14.5 V14.3'),
        ('topic', 'folder topic category organized document tabs', folder_body,
         'M8 10.5 H16 M8 13 H16 M8 15.5 H13'),
        ('newspaper', 'news article press paper publication',
         'M6.5 5 Q6.5 3.5 8 3.5 H19 Q21 3.5 21 5.5 V17 Q21 20 18 20 H6 Q3 20 3 17 V9.5 H6.5 Z',
         'M6.5 10 V17 Q6.5 20 5 20 M10 7.5 H17.5 M10 11 H17.5 M10 14.5 H15.5'),
        ('text-snippet', 'excerpt page short text file fragment', file_body,
         file_fold+' M8.5 10.8 H15 M8.5 14 H15.5 M8.5 17.2 H13'),
        ('file-move', 'move directory file right transfer relocation', file_body,
         file_fold+' M8.5 14 H15.8 M13.3 11.5 L15.8 14 L13.3 16.5'),
        ('file-rename', 'rename file name title edit text cursor', file_body,
         file_fold+' M12 10.5 V17.5 M9.7 10.5 H14.3 M9.7 17.5 H14.3'),
        ('delete-forever', 'permanent deletion empty trash remove x',
         'M5.1 7.5 H8.5 V5 Q8.5 3.5 10 3.5 H14 Q15.5 3.5 15.5 5 V7.5 H18.9 L18 18.4 Q17.8 21 15.2 21 H8.8 Q6.2 21 6 18.4 Z',
         'M10.8 6.5 H13.2 M9.8 11.7 L14.2 16.1 M14.2 11.7 L9.8 16.1'),
        ('unarchive', 'recover archive box extract restore arrow',
         box(4,5,20,20,2.7), 'M4.7 9.5 H19.3 M12 17 V12.2 M9.5 14.7 L12 12.2 L14.5 14.7'),
        ('move-to-inbox', 'inbox tray download receive drop file',
         'M3 13.5 L5.5 8.5 H8 L9 13.5 H15 L16 8.5 H18.5 L21 13.5 V17 Q21 20 18 20 H6 Q3 20 3 17 Z',
         'M12 3.5 V10.5 M9.4 7.9 L12 10.5 L14.6 7.9'),
        ('file-present', 'document attachment paperclip included', file_body,
         file_fold+' M14.8 12.5 L11.5 16.4 A1.7 1.7 0 0 1 9 14.1 L11.8 10.8 Q12.5 10 13.4 10.7 Q14.2 11.4 13.5 12.3 L11.2 15'),
        ('find-in-page', 'search document text lookup magnifier file', file_body,
         file_fold+' '+circle(11.2,13.1,2.45)+' M12.9 14.8 L15.3 17.2'),
        ('snippet-folder', 'folder short notes text snippets collection', folder_body,
         'M9 9.7 H15 V16.5 H9 Z M11.5 13 H12.5'),
    ],
}


bluetooth_mark = 'M8.3 8.5 L16 15.5 L12 18.5 V5.5 L16 8.5 L8.3 15.5'
device_batch = {
    'Devices': [
        ('bluetooth-connected', 'bluetooth paired peripheral active wireless', disc,
         bluetooth_mark+' M6 11.9 V12.1 M18.4 11.9 V12.1'),
        ('bluetooth-off', 'bluetooth disabled unavailable wireless pairing', disc,
         bluetooth_mark+' M4.5 4.5 L19.5 19.5'),
        ('cellular-signal', 'mobile phone reception network bars strength',
         box(4,15,7,20,1)+box(10.5,10,13.5,20,1)+box(17,4,20,20,1), ''),
        ('screen-rotation', 'rotate orientation portrait landscape auto device',
         box(6.5,3.5,16.5,20.5,2.6),
         'M10 6.5 H13 M11.4 17.4 H11.6 M19 8.4 Q22 12 19 15.6 M18.8 12.7 L19 15.6 L21.7 14.9 M4.3 9.2 Q2 12 4.3 14.8'),
        ('nfc', 'near field contactless connection tap pairing', panel,
         'M7.5 15.5 V8.5 L12 15.5 V8.5 M14.6 8.6 A4.8 4.8 0 0 1 14.6 15.4 M17 7 A7 7 0 0 1 17 17'),
        ('memory', 'ram memory hardware computer storage chip',
         box(3,6.5,21,16.2,2),
         'M6.5 10 V12.8 M10.2 10 V12.8 M13.8 10 V12.8 M17.5 10 V12.8 M7 16.2 V19 M12 16.2 V19 M17 16.2 V19'),
        ('developer-board', 'microcontroller circuit board hardware chip', box(4,3,20,21,2.5),
         box(8,7,14,13,1.1)+' M14 8.5 H17 M14 11.5 H17 M9.5 13 V17 M12.5 13 V15 L15 17'),
        ('screenshot', 'capture screenshot screen image device',
         box(6.5,3,17.5,21,2.5),
         'M9.2 9 V7.8 H10.4 M13.6 7.8 H14.8 V9 M14.8 12.4 V13.6 H13.6 M10.4 13.6 H9.2 V12.4 M11.4 17.7 H12.6'),
        ('cable', 'wired plug wire connector charging data',
         box(3.5,5,8.5,10,1.3)+box(15.5,14,20.5,19,1.3),
         'M6 3 V5 M18 19 V21 M6 10 V15.5 A3 3 0 0 0 12 15.5 V8.5 A3 3 0 0 1 18 8.5 V14'),
        ('lan', 'ethernet local area network rj45 wired jack',
         'M3.5 7 Q3.5 4.5 6 4.5 H18 Q20.5 4.5 20.5 7 V16 Q20.5 18.5 18 18.5 H6 Q3.5 18.5 3.5 16 Z',
         'M7 8.5 H17 V13.5 H14.5 V15.5 H9.5 V13.5 H7 Z M10 8.5 V10.5 M14 8.5 V10.5'),
        ('devices', 'multiple devices cross platform desktop and phone',
         'M3 6 Q3 4 5 4 H16 Q18 4 18 6 V8 H13 Q11 8 11 10 V16 H5 Q3 16 3 14 Z '+box(14,10.5,21,21,1.7),
         'M7 16 V20 M4.5 20 H9.5 M17.4 18.2 H17.6'),
    ],
    'System': [
        ('wifi-off', 'wifi offline disabled network no internet', disc,
         'M6 10 Q12 4.5 18 10 M8.7 13 Q12 10 15.3 13 M12 16 V16.2 M4.5 4.5 L19.5 19.5'),
        ('airplane-mode', 'airplane flight mode network offline travel', disc,
         'M12 6.2 V17.3 M12 9 L6.8 12.8 M12 9 L17.2 12.8 M12 15 L9.3 17 M12 15 L14.7 17'),
        ('battery-charging', 'battery charging full power energy lightning', box(3,7,19,17,2.4),
         'M21.5 10 V14 M11.6 8.6 L8.9 12.3 H13.2 L10.8 15.4'),
        ('battery-alert', 'battery low empty warning error energy', box(3,7,19,17,2.4),
         'M21.5 10 V14 M11 9.6 V11.8 M11 14.3 V14.5'),
        ('brightness-high', 'bright display sunlight sun maximum', circle(12,12,4.4),
         'M12 2.8 V4.5 M12 19.5 V21.2 M2.8 12 H4.5 M19.5 12 H21.2 M5.4 5.4 L6.6 6.6 M17.4 17.4 L18.6 18.6 M5.4 18.6 L6.6 17.4 M17.4 6.6 L18.6 5.4'),
        ('brightness-low', 'dim display brightness minimum sunlight', circle(12,12,3.4),
         'M12 4.5 V5.5 M12 18.5 V19.5 M4.5 12 H5.5 M18.5 12 H19.5 M6.7 6.7 L7.4 7.4 M16.6 16.6 L17.3 17.3 M6.7 17.3 L7.4 16.6 M16.6 7.4 L17.3 6.7'),
        ('gps-fixed', 'position gps my location current coordinates target', circle(12,12,6.7),
         circle(12,12,2.5)+' M12 2.8 V5.3 M12 18.7 V21.2 M2.8 12 H5.3 M18.7 12 H21.2'),
        ('data-usage', 'mobile data usage network quota meter', circle(12,12,8.8),
         'M12 5.8 V8 M12 5.8 A6.2 6.2 0 0 1 17.3 15.2 M8.3 16.9 A6.2 6.2 0 0 1 6.8 8.6 M12 12 L15.4 9.5'),
        ('widgets', 'dashboard modules tiles home screen blocks layout',
         box(3.5,4.5,10,11,1.3)+box(3.5,14,10,20.5,1.3)+box(13.5,14,20,20.5,1.3)+
         'M17.1 3.5 L21 7.4 L17.1 11.3 L13.2 7.4 Z', ''),
    ],
}


cart_body = 'M5.8 6.5 H20.5 L18.6 13.9 Q18.2 15.2 16.9 15.2 H8.7 Q7.5 15.2 7.2 14 Z'
cart_details = 'M3 4.2 H5.3 L5.8 6.5 '+circle(9.1,19,1)+circle(17.1,19,1)
receipt_body = 'M5.5 5 Q5.5 3.5 7 3.5 H17 Q18.5 3.5 18.5 5 V20.5 L15.2 18.1 L12 20.5 L8.8 18.1 L5.5 20.5 Z'
money_mark = 'M14.9 8.6 H11.5 Q9.4 8.6 9.4 10.25 Q9.4 11.9 11.5 11.9 H12.5 Q14.6 11.9 14.6 13.6 Q14.6 15.3 12.5 15.3 H9.1 M12 6.8 V8.6 M12 15.3 V17.1'
store_body = 'M4.6 9.7 L6.5 4.5 H17.5 L19.4 9.7 V18.4 Q19.4 20 17.8 20 H6.2 Q4.6 20 4.6 18.4 Z'
commerce_batch = {
    'Commerce': [
        ('shopping-cart', 'checkout ecommerce buy retail trolley', cart_body,
         cart_details),
        ('shopping-cart-add', 'add to shopping cart buy plus ecommerce', cart_body,
         cart_details+' M13 8.8 V13 M10.9 10.9 H15.1'),
        ('shopping-cart-remove', 'remove from shopping cart ecommerce', cart_body,
         cart_details+' M10.6 10.8 H15.4'),
        ('store', 'shop retail business location storefront', store_body,
         'M4.8 10 H19.2 M8 19.2 V13.8 H12 V19.2 M15 14 H16.5'),
        ('storefront', 'shop awning retail local business physical storefront', store_body,
         'M4.7 9.8 Q7.1 13 9.5 9.8 Q12 13 14.5 9.8 Q16.9 13 19.3 9.8 M9 15.1 H15 V17.8 H9 Z'),
        ('credit-card', 'debit payment card bank checkout stripe', card,
         'M3.7 9.5 H20.3 M7 14.8 H11.5 M14.5 14.8 H16.5'),
        ('payment', 'tap to pay contactless card payment terminal',
         box(3.5,9.5,14.5,18.5,2.4),
         'M4.1 13 H13.9 M7 16 H9.5 M15.7 7.2 Q18.9 10.5 15.7 13.8 M18.7 5 Q23.2 10.5 18.7 16'),
        ('wallet', 'money cash account balance leather cards',
         box(3.5,5.5,19.5,19,2.8), 'M19.5 10 H15.5 A2.5 2.5 0 0 0 15.5 15 H19.5 M15.4 12.5 H15.6'),
        ('bank', 'account balance institution courthouse finance',
         'M3 8.8 L11 3.9 Q12 3.3 13 3.9 L21 8.8 Z',
         'M5.5 12 V16.5 M12 12 V16.5 M18.5 12 V16.5 M3.7 20.3 H20.3'),
        ('receipt', 'transaction receipt bill payment invoice', receipt_body,
         'M9 8.8 H15 M9 12.6 H12.5'),
        ('receipt-long', 'detailed itemized invoice transaction tax receipt', receipt_body,
         'M8.8 7.9 H10.8 M13.3 7.9 H15.5 M8.8 11.5 H10.8 M13.3 11.5 H15.5 M8.8 15.1 H10.8 M13.3 15.1 H15.5'),
        ('savings', 'piggy bank reserve deposit money coins saving',
         'M4 11.4 Q4.9 7 9.1 6.5 L11 4.2 Q11.8 3.4 12.8 4.4 L14.7 6.5 Q17.5 7.2 18.8 9.5 H21 V14.5 H18.8 Q17.9 16.4 16.5 17 V20 H13.5 V18 H9.5 V20 H6.5 V17 Q4 15.5 4 11.4 Z',
         'M6.6 10 H10 M15.7 10.8 H15.9 M4 11.4 Q2.8 11.4 2.6 9.9'),
        ('paid', 'payment complete settled check confirmed',
         box(3,5.5,21,18.5,3), 'M8.4 12 L10.8 14.4 L15.6 9.6'),
        ('dollar', 'currency money usd dollar cash', disc, money_mark),
        ('euro', 'currency money eur european euro cash', disc,
         'M15.8 8 Q14.9 7 13.3 7 Q9.4 7 9.4 12 Q9.4 17 13.3 17 Q14.9 17 15.8 16 M7.7 10.5 H13 M7.7 13.5 H13'),
        ('pound', 'currency money gbp sterling uk pound', disc,
         'M15.5 8.4 Q14.4 7.2 12.8 7.2 Q10.1 7.2 10.1 10.1 V12.8 Q10.1 15.4 8.3 16.3 H15.4 M8 12 H13.4'),
        ('yen', 'currency money jpy japan yuan yen', disc,
         'M8 7.5 L12 11.8 L16 7.5 M12 11.8 V16.8 M8.8 12.3 H15.2 M8.8 14.8 H15.2'),
        ('bitcoin', 'currency money btc crypto bitcoin', disc,
         'M9 8 H12.8 Q15.8 8 15.8 10 Q15.8 11.8 12.8 11.8 H10 M12.8 11.8 Q16 11.8 16 13.9 Q16 16 12.8 16 H9 M10 8 V16 M12 6.2 V8 M12 16 V17.8'),
        ('pix', 'brazil brazilian instant payment transferencia pagamento pix',
         'M10.2 4.1 Q12 2.3 13.8 4.1 L19.9 10.2 Q21.7 12 19.9 13.8 L13.8 19.9 Q12 21.7 10.2 19.9 L4.1 13.8 Q2.3 12 4.1 10.2 Z',
         'M5 9.6 H7.6 Q8.4 9.6 9.1 8.9 L11 7 Q12 6 13 7 L14.9 8.9 Q15.6 9.6 16.4 9.6 H19 M5 14.4 H7.6 Q8.4 14.4 9.1 15.1 L11 17 Q12 18 13 17 L14.9 15.1 Q15.6 14.4 16.4 14.4 H19'),
        ('percent', 'percentage rate promotion proportion ratio', disc,
         circle(9,9.2,1.15)+circle(15,14.8,1.15)+' M8.5 15.8 L15.5 8.2'),
        ('discount', 'sale markdown coupon promotion deal burst',
         'M12 3.2 L14.5 5.8 L18.1 5.8 L18.2 9.4 L20.8 12 L18.2 14.6 L18.1 18.2 H14.5 L12 20.8 L9.5 18.2 H5.9 L5.8 14.6 L3.2 12 L5.8 9.4 L5.9 5.8 H9.5 Z',
         'M9.2 15 L14.8 9 M9.1 9.1 H9.3 M14.7 14.9 H14.9'),
        ('point-of-sale', 'pos checkout cashier cash register terminal',
         box(3.5,11,20.5,20.5,2.5)+box(7,3.5,17,8,1.3),
         'M12 8 V11 M7.5 14.5 H9.5 M14.5 14.5 H16.5 M9.5 17.5 H14.5'),
        ('loyalty', 'reward points membership loyalty card customer', card,
         'M12 9.5 Q9.6 7.4 8 9.9 Q6.5 12.5 12 15.4 Q17.5 12.5 16 9.9 Q14.4 7.4 12 9.5 Z'),
        ('request-quote', 'price estimate proposal quote invoice bid', file_body,
         file_fold+' M8.5 11 H13 M8.5 14 H11 M13.2 15 Q13.2 13.4 14.9 13.4 Q16.5 13.4 16.5 14.8 Q16.5 15.6 15 16.4 V17 M15 19 V19.2'),
        ('price-check', 'verified price amount confirm offer',
         box(3.5,5.5,20.5,18.5,2.7),
         'M7.2 12 H9.4 M12 12.8 L14.2 15 L17.2 10.6'),
        ('currency-exchange', 'convert money foreign exchange fx exchange rate', disc,
         'M6.8 9.3 H16.8 M14.6 7.1 L16.8 9.3 L14.6 11.5 M17.2 14.7 H7.2 M9.4 12.5 L7.2 14.7 L9.4 16.9'),
        ('shopping-basket', 'groceries retail handheld basket market',
         'M3.3 9.5 H20.7 L18.9 17.9 Q18.5 20 16.4 20 H7.6 Q5.5 20 5.1 17.9 Z',
         'M7.8 9.5 L10 4 M16.2 9.5 L14 4 M9 13.5 V16.5 M15 13.5 V16.5'),
        ('mall', 'shopping center shopping centre retail stores building',
         box(3.5,7,20.5,20.5,2.5), 'M7 7 V4 H17 V7 M7.4 11.5 H8.6 M11.4 11.5 H12.6 M15.4 11.5 H16.6 M9.5 19.6 V15.5 H14.5 V19.6'),
    ],
}


place_door = box(4,5,20,20.5,2.2)
pin_body = 'M12 20.3 S5.5 14.4 5.5 9.6 A6.5 6.5 0 0 1 18.5 9.6 C18.5 14.4 12 20.3 12 20.3 Z'
runner_head = circle(14.7,5.5,2.1)
places_batch = {
    'Navigation': [
        ('map', 'folded map location geography wayfinding',
         'M3.5 6.3 L8.8 4.3 L15.2 6.4 L20.5 4.5 V17.7 L15.2 19.7 L8.8 17.6 L3.5 19.5 Z',
         'M8.8 4.9 V16.9 M15.2 7.1 V19.1'),
        ('directions', 'wayfinding sign road turn navigation',
         'M10.8 3.7 Q12 2.5 13.2 3.7 L20.3 10.8 Q21.5 12 20.3 13.2 L13.2 20.3 Q12 21.5 10.8 20.3 L3.7 13.2 Q2.5 12 3.7 10.8 Z',
         'M8.2 15.5 V11.3 H15.7 M13.2 8.8 L15.7 11.3 L13.2 13.8'),
        ('navigation-arrow', 'gps location cursor direction heading near me pointer',
         'M4.5 10.8 L19.4 4.2 Q20.5 3.7 20 4.9 L13.4 19.6 Q12.8 20.9 12.2 19.6 L10.1 13.9 L4.6 12 Q3.2 11.5 4.5 10.8 Z',
         'M10.2 13.8 L16.4 7.6'),
        ('pin-drop', 'mark position map pin destination', pin_body,
         circle(12,9.5,2.2)+' M6.5 21.7 H17.5'),
        ('location-add', 'add place waypoint new map pin', pin_body,
         'M12 6.6 V12.8 M8.9 9.7 H15.1'),
        ('route', 'journey path itinerary waypoints track',
         circle(6,17.5,2.5)+circle(18,6.5,2.5),
         'M8.5 17.5 H15.5 Q19 17.5 19 14.8 Q19 12.2 15.5 12.2 H8.5 Q5 12.2 5 9.4 Q5 6.5 8.5 6.5 H15.5'),
        ('route-alternate', 'route branch alternative detour path choice', disc,
         'M9 16.5 V13 Q9 11.5 10.2 10.8 L15.7 7.3 M12.5 7 L15.7 7.3 L15 10.5 M11.4 13.1 L15.8 16.6 M12.6 17 L15.8 16.6 L15.2 13.5'),
    ],
    'Places': [
        ('hospital', 'medical center emergency clinic healthcare', place_door,
         'M12 7.8 V13.8 M9 10.8 H15 M9.5 19.8 V16.5 H14.5 V19.8'),
        ('pharmacy', 'drugstore health medicine prescription shop', disc,
         'M7.5 10 H16.5 Q15.8 14 12 14 Q8.2 14 7.5 10 Z M12 14 V17 M9.5 17 H14.5 M13.5 8.5 L16.5 6.5'),
        ('parking', 'car park parking lot space garage', panel,
         'M9 17 V7.8 H12.8 A2.5 2.5 0 0 1 12.8 12.8 H9'),
        ('gas-station', 'fuel petrol diesel pump service station',
         box(4,3.5,14.5,20,2), 'M7 7 H11.5 V11.5 H7 Z M14.5 11 H16 Q17.5 11 17.5 13 V15.8 Q17.5 17.5 19 17.5 Q20.5 17.5 20.5 15.8 V9.5 L18.6 7.6'),
        ('grocery-store', 'grocer supermarket food shop produce location',
         'M4.5 8.5 L6.5 4 H17.5 L19.5 8.5 V18.5 Q19.5 20 18 20 H6 Q4.5 20 4.5 18.5 Z',
         'M4.8 9 H19.2 M7.6 13 H16.4 L15.4 16.9 H8.6 Z M10 13 L11 11 M14 13 L13 11'),
        ('hotel', 'lodging resort accommodation inn building', place_door,
         'M8 8.5 V14 M12 8.5 V14 M8 11.25 H12 M15.5 9.3 H16 M15.5 12.3 H16 M9.5 19.8 V16.7 H14.5 V19.8'),
        ('atm', 'cash machine bank automated teller withdrawal',
         box(4.5,3,19.5,21,2.5),
         'M8 6.5 H16 V11 H8 Z M7.5 15.2 H16.5 M9.4 17.8 H14.6'),
        ('police-station', 'police law enforcement public safety station',
         'M12 3.3 Q15.6 5.5 19.2 5.7 V11 Q19.2 16.2 12 20.7 Q4.8 16.2 4.8 11 V5.7 Q8.4 5.5 12 3.3 Z',
         'M12 8 L13.2 10.6 H16 L13.8 12.4 L14.5 15.1 L12 13.6 L9.5 15.1 L10.2 12.4 L8 10.6 H10.8 Z'),
        ('fire-station', 'fire department emergency fire service building', place_door,
         'M12 7.6 Q14.9 10.4 14.9 12.5 Q14.9 15.3 12 15.3 Q9.1 15.3 9.1 12.6 Q9.1 11.1 10.6 9.9 Q10.8 11 11.4 11.3 Q12.1 9.8 12 7.6 Z M8.5 17.8 H15.5'),
        ('library', 'public library books reading study building', place_door,
         'M7.5 10 Q10 9.7 12 11 Q14 9.7 16.5 10 V15 Q14 14.7 12 16 Q10 14.7 7.5 15 Z M12 11 V16'),
        ('museum', 'museum gallery art exhibition cultural venue',
         'M3.5 7.8 L12 3.5 L20.5 7.8 V9.5 H3.5 Z',
         'M5.5 12.8 V16.5 M18.5 12.8 V16.5 M3.8 20 H20.2 M10 13 L12 11 L14 13 L12 15 Z'),
        ('school', 'education campus elementary classroom academy',
         'M4 9.8 L12 4 L20 9.8 V18.4 Q20 20.5 17.9 20.5 H6.1 Q4 20.5 4 18.4 Z',
         circle(12,9.8,1.6)+' M9.7 20 V14.7 H14.3 V20 M7 14.5 V16.8 M17 14.5 V16.8'),
        ('park', 'public park tree recreation garden outdoor',
         'M7 13 Q4.8 13 4.8 10.6 Q4.8 8.8 6.8 8.2 Q6.6 5.9 9.3 5.2 Q10 3.3 12 3.3 Q14.1 3.3 14.9 5.3 Q17.5 5.8 17.1 8.2 Q19.2 8.9 19.2 10.7 Q19.2 13 17 13 Z',
         'M12 10.5 V20 M6 20 H18'),
        ('airport', 'terminal airport departures air traffic control tower',
         box(5.5,4,18.5,10.5,2),
         'M7.8 7.3 H16.2 M9 10.5 L9.5 13.5 V19.5 M15 10.5 L14.5 13.5 V19.5 M6.7 20 H17.3'),
        ('taxi', 'cab rideshare local vehicle pickup',
         'M5.2 9 L6.8 6 H17.2 L18.8 9 L20.5 11.5 V17.5 H3.5 V11.5 Z',
         'M9.3 6 V3.7 H14.7 V6 M5.5 9.5 H18.5 M6.8 13.3 H8 M16 13.3 H17.2 M6 17.5 V20.3 M18 17.5 V20.3'),
        ('walking', 'walk pedestrian directions stroll person', runner_head,
         'M12.5 8.5 L10.8 13.5 L8 20.5 M12.5 8.5 L16 11.8 H19 M12 9 L9.1 11.4 L6.3 11.5 M10.8 13.5 L15.6 16 L17 20.5'),
        ('running', 'run jog pedestrian directions move fast person', runner_head,
         'M12.3 8.5 L10 13.2 L6.5 18 L3.7 18.5 M12.3 8.5 L16.2 11 L19.9 9.5 M11.6 8.8 L8.1 8.1 L5.3 11.4 M10 13.2 L15.3 14.8 L16.9 20.1'),
        ('ev-station', 'electric vehicle charging station plug battery',
         box(4,3.5,14.5,20,2), 'M9.8 6.8 L7.4 11 H11.9 L9.3 15 M14.5 11.5 H16 Q17.5 11.5 17.5 13 V15.8 Q17.5 17.5 19 17.5 Q20.5 17.5 20.5 15.8 V11 M18.9 10.5 H21'),
        ('subway', 'metro underground train rail transit station',
         'M6 6 A3 3 0 0 1 9 3 H15 A3 3 0 0 1 18 6 V15.8 A3 3 0 0 1 15 18.8 H9 A3 3 0 0 1 6 15.8 Z',
         'M8.8 7.2 H15.2 V11.5 H8.8 Z M9.3 15 H9.5 M14.5 15 H14.7 M8.7 18.8 L7 21.3 M15.3 18.8 L17 21.3'),
        ('tram', 'streetcar trolley light rail train overhead transit',
         box(5.5,7.5,18.5,18.5,2.6),
         'M9.2 3.5 H14.8 L12 7.5 M8.8 11 H15.2 M9 15 H9.2 M14.8 15 H15 M8.6 18.5 L7 21 M15.4 18.5 L17 21'),
    ],
    'Transportation': [
        ('motorcycle', 'motorbike two wheeler scooter vehicle',
         circle(6.1,16.6,3)+circle(17.9,16.6,3),
         'M6.1 16.6 L9.6 11.3 H14.6 M9.6 11.3 L12 16.6 H17.9 L15.4 8.5 H13.2 M8.2 11.3 H10.3'),
        ('electric-scooter', 'escooter kick scooter micromobility vehicle',
         circle(5.6,18,2.4)+circle(18.4,18,2.4),
         'M5.6 15.6 H13.3 L16.3 13.5 M18.4 18 L14.8 4.4 H18'),
        ('electric-car', 'electric vehicle ev battery car zero emission',
         'M5.2 9 L6.8 5.3 H17.2 L18.8 9 L20.5 11.5 V17.5 H3.5 V11.5 Z',
         'M5.5 9.3 H8.5 M15.5 9.3 H18.5 M12.6 8.3 L10.1 12.3 H13.9 L11.7 15.8 M6 17.5 V20.3 M18 17.5 V20.3'),
    ],
}
