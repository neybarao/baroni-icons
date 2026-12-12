"""Monochrome interface symbols for the U.S. DOT placard category."""

from icons import circle

diamond = 'M11 2.8Q12 1.8 13 2.8L21.2 11Q22.2 12 21.2 13L13 21.2Q12 22.2 11 21.2L2.8 13Q1.8 12 2.8 11Z'
flame = 'M12.1 6.8Q12.2 9.3 14.25 10.4Q16 11.6 16 13.5Q16 17.1 12.1 17.1Q8 17.1 8 13.6Q8 11.5 9.8 9.9L10.1 11.6Q12.1 10.5 12.1 6.8Z'
explosion = 'M12 7V17 M7.67 9.5L16.33 14.5 M7.67 14.5L16.33 9.5'
tank = 'M8.05 12.75L13.65 9.5Q15.45 8.45 16.45 10.1Q17.45 11.75 15.65 12.8L10.05 16.05Q8.25 17.1 7.3 15.45Q6.35 13.8 8.05 12.75Z M16 9.2L17.05 8.6'
skull = 'M9 14.25Q7.4 13.65 7.4 11.25Q7.4 7.7 12 7.7Q16.6 7.7 16.6 11.25Q16.6 13.65 15 14.25L14.5 16.6H9.5Z M9.9 11.45h.02 M14.1 11.45h.02'
oxidizer = circle(12, 14.1, 2.4) + 'M11 11.8Q9.7 10.1 12.45 7Q12.7 8.9 14 9.6Q14.85 10.3 13.65 12'
droplet = 'M12 6.9C10.6 9.5 8 11.75 8 13.9A4 3.65 0 0 0 16 13.9C16 11.75 13.4 9.5 12 6.9Z'
radiation = circle(12, 12, 1.2) + 'M6.004 11.791A6 6 0 0 1 8.820 6.912L10.543 9.668A2.75 2.75 0 0 0 9.252 11.904Z M15.180 6.912A6 6 0 0 1 17.996 11.791L14.748 11.904A2.75 2.75 0 0 0 13.457 9.668Z M14.817 17.298A6 6 0 0 1 9.183 17.298L10.709 14.428A2.75 2.75 0 0 0 13.291 14.428Z'
corrosion = 'M8.2 8.8L11 10.2L10 11L7.8 9.9 M13.6 8.7L16 9.9L15.2 10.9L13.2 9.8 M10.8 12.6h.02 M14.5 12.6h.02 M8.6 15.2H15.7'
stripes = 'M8.5 9.1V14.1 M12 7.1V14.1 M15.5 9.1V14.1 M8 14.1H16'
danger = 'M12 7.8V12.9 M12 16.1h.02'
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
    ('poison-gas', '2.3 poison gas toxic inhalation class division', '2.3', skull),
    ('flammable-liquid', '3 flammable liquid fire class', '3', flame),
    ('flammable-solid', '4.1 flammable solid striped class division', '4.1', flame),
    ('spontaneously-combustible', '4.2 spontaneously combustible pyrophoric class division', '4.2', flame),
    ('dangerous-when-wet', '4.3 dangerous when wet water reactive class division', '4.3', flame),
    ('oxidizer', '5.1 oxidizer oxidising agent flame over circle class division', '5.1', oxidizer),
    ('organic-peroxide', '5.2 organic peroxide flame class division', '5.2', flame),
    ('poison', '6.1 poison toxic skull and crossbones class division', '6.1', skull),
    ('radioactive', '7 radioactive radiation trefoil class', '7', ''),
    ('corrosive', '8 corrosive corrosion acid class', '8', corrosion),
    ('miscellaneous', '9 miscellaneous striped hazard lithium class', '9', stripes),
    ('oxygen', '2 oxygen oxidizing gas class', '2', oxidizer),
    ('dangerous', 'mixed cargo dangerous multiple classes warning', '', danger),
    ('combustible', '3 combustible liquid fire class', '3', droplet),
    ('gasoline', '3 gasoline petrol motor fuel class', '3', lightning),
    ('fuel-oil', '3 fuel oil petroleum diesel class', '3', droplet),
    ('poison-inhalation-hazard', '6.1 poison inhalation hazard skull toxic class division', '6', skull),
]

number_glyphs = {
    '1': ('010','110','010','010','111'),
    '4': ('101','101','111','001','001'),
    '5': ('111','100','110','001','110'),
    '6': ('011','100','110','101','010'),
    '.': ('0','0','0','0','1'),
}

hazmat_placards = {'HazMat Placards': []}
hazmat_labels = {}
for name, keywords, number, symbol in entries:
    filled_detail = radiation if name == 'radioactive' else ''
    name = f'hazmat-{name}'
    hazmat_placards['HazMat Placards'].append((name, f'dot phmsa hazard placard {keywords}', diamond, symbol))
    if filled_detail:
        hazmat_labels[name] = filled_detail
    if symbol or filled_detail or not number:
        continue
    glyphs = [number_glyphs[char] for char in number]
    columns = sum(len(glyph[0]) for glyph in glyphs) + len(glyphs) - 1
    unit = 1.09
    y = 9.35
    x = 12 - columns * unit / 2
    paths = []
    for glyph in glyphs:
        for row, pixels in enumerate(glyph):
            for column, pixel in enumerate(pixels):
                if pixel == '1':
                    paths.append(f'M{x+column*unit:.3f} {y+row*unit:.3f}h{unit}v{unit}h{-unit}Z')
        x += (len(glyph[0]) + 1) * unit
    hazmat_labels[name] = ''.join(paths)
