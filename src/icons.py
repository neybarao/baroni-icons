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
