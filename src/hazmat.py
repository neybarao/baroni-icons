"""Monochrome interface symbols for the U.S. DOT placard category."""

from icons import circle

diamond = 'M11 2.8Q12 1.8 13 2.8L21.2 11Q22.2 12 21.2 13L13 21.2Q12 22.2 11 21.2L2.8 13Q1.8 12 2.8 11Z'
flame = 'M12 6.9C12.3 9.1 15 9.9 15 12C15 13.6 13.7 14.5 12 14.5S9 13.3 9 11.9C9 10.8 9.5 10 10.4 9.2L10.7 10.5Q12.1 9.2 12 6.9Z'
explosion = 'M11.5 14L8 12.7L10.7 11.7L8.7 8.8L11.7 10.2L12.5 7L13.3 10.3L15.9 9.5L14.3 12.1L16.5 13.4L13.5 13.7'
tank = 'M9 11.8L13.5 9.7Q15 9.1 15.6 10.4Q16.2 11.7 14.9 12.3L10.3 14.4Q9 15 8.5 13.8Q7.9 12.4 9 11.8Z M14.9 9.7L15.9 9.2'
skull = 'M9.6 11.7Q8.6 11.4 8.6 10.4Q8.6 7.8 12 7.8Q15.4 7.8 15.4 10.4Q15.4 11.4 14.4 11.7L13.7 12.1V13.4H10.3V12.1Z M10.6 10.3h.02 M13.4 10.3h.02'
bones = 'M8.6 13.9L10 14.7 M15.4 13.9L14 14.7'
oxidizer = circle(12, 12.45, 1.95) + 'M11 10.8Q10 9.3 12.4 7Q12.8 8.8 13.6 9.3Q14.4 10 13.3 11'
droplet = 'M12 7.5C10.8 9.5 9 11.2 9 12.4a3 2.3 0 0 0 6 0C15 11.2 13.2 9.5 12 7.5Z'
radiation = 'M11.1 9.9L10.2 8.2Q12 7.2 13.8 8.2L12.9 9.9 M10.4 11.4H8.5Q8.5 13.2 10.1 14.1L11.1 12.5 M13.6 11.4H15.5Q15.5 13.2 13.9 14.1L12.9 12.5 M12 11.1h.02'
corrosion = 'M8.2 8.8L11 10.2L10 11L7.8 9.9 M13.6 8.7L16 9.9L15.2 10.9L13.2 9.8 M10.8 12.3h.02 M14.5 12.3h.02 M8.6 14.2H15.7'
stripes = 'M8.5 9V12.7 M12 7V12.7 M15.5 9V12.7 M7.5 13H16.5'
danger = 'M12 7.6V12 M12 14.3h.02 M8.2 11.2H7 M15.8 11.2H17'
lightning = 'M12.9 7.5L9.5 11.6H12L11.1 14.4L14.6 10.3H12.1Z'

entries = [
    ('explosives-1-1', '1.1 explosives mass explosion class division', '1.1', explosion),
    ('explosives-1-2', '1.2 explosives projection hazard class division', '1.2', explosion),
    ('explosives-1-3', '1.3 explosives fire hazard class division', '1.3', explosion),
    ('explosives-1-4', '1.4 explosives minor hazard class division', '1.4', ''),
    ('explosives-1-5', '1.5 explosives blasting agents class division', '1.5', ''),
    ('explosives-1-6', '1.6 explosives insensitive articles class division', '1.6', ''),
    ('flammable-gas', '2.1 flammable gas propane class division', '2.1', flame),
    ('non-flammable-gas', '2.2 nonflammable gas compressed cylinder class division', '2.2', tank),
    ('poison-gas', '2.3 poison gas toxic inhalation class division', '2.3', skull + bones),
    ('flammable-liquid', '3 flammable liquid fire class', '3', flame),
    ('flammable-solid', '4.1 flammable solid striped class division', '4.1', flame + 'M7.1 10.7V12.6 M16.9 10.7V12.6'),
    ('spontaneously-combustible', '4.2 spontaneously combustible pyrophoric class division', '4.2', flame + 'M6.8 12.5H7.5 M16.5 12.5H17.2'),
    ('dangerous-when-wet', '4.3 dangerous when wet water reactive class division', '4.3', flame + 'M7.1 12h.02 M16.9 12h.02'),
    ('oxidizer', '5.1 oxidizer oxidising agent flame over circle class division', '5.1', oxidizer),
    ('organic-peroxide', '5.2 organic peroxide flame class division', '5.2', flame),
    ('poison', '6.1 poison toxic skull and crossbones class division', '6.1', skull + bones),
    ('radioactive', '7 radioactive radiation trefoil class', '7', radiation),
    ('corrosive', '8 corrosive corrosion acid class', '8', corrosion),
    ('miscellaneous', '9 miscellaneous striped hazard lithium class', '9', stripes),
    ('oxygen', '2 oxygen oxidizing gas class', '2', oxidizer),
    ('dangerous', 'mixed cargo dangerous multiple classes warning', '', danger),
    ('combustible', '3 combustible liquid fire class', '3', droplet),
    ('gasoline', '3 gasoline petrol motor fuel class', '3', lightning),
    ('fuel-oil', '3 fuel oil petroleum diesel class', '3', droplet + 'M7.1 12h.02 M16.9 12h.02'),
    ('poison-inhalation-hazard', '6.1 poison inhalation hazard skull toxic class division', '6', skull + 'M7.1 12h.02 M16.9 12h.02'),
]

number_glyphs = {
    '1': ('010','110','010','010','111'),
    '2': ('110','001','010','100','111'),
    '3': ('111','001','011','001','111'),
    '4': ('101','101','111','001','001'),
    '5': ('111','100','110','001','110'),
    '6': ('011','100','110','101','010'),
    '7': ('111','001','010','010','010'),
    '8': ('010','101','010','101','010'),
    '9': ('010','101','011','001','110'),
    '.': ('0','0','0','0','1'),
}

hazmat_placards = {'HazMat Placards': []}
hazmat_labels = {}
for name, keywords, number, symbol in entries:
    name = f'hazmat-{name}'
    hazmat_placards['HazMat Placards'].append((name, f'dot phmsa hazard placard {keywords}', diamond, symbol))
    if not number:
        continue
    glyphs = [number_glyphs[char] for char in number]
    columns = sum(len(glyph[0]) for glyph in glyphs) + len(glyphs) - 1
    unit = .60 if symbol else 1.09
    y = 15.65 if symbol else 9.35
    x = 12 - columns * unit / 2
    paths = []
    for glyph in glyphs:
        for row, pixels in enumerate(glyph):
            for column, pixel in enumerate(pixels):
                if pixel == '1':
                    paths.append(f'M{x+column*unit:.3f} {y+row*unit:.3f}h{unit}v{unit}h{-unit}Z')
        x += (len(glyph[0]) + 1) * unit
    hazmat_labels[name] = ''.join(paths)
