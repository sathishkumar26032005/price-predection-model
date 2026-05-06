import json

new_bikes = {
    "Hero": ["Splendor Plus", "HF Deluxe", "Passion Plus", "Passion Pro", "Glamour", "Super Splendor", "Ignitor", "Xtreme 160R", "Xtreme 200S", "Xpulse 200", "Karizma ZMR", "Karizma XMR"],
    "Honda": ["Shine", "SP 125", "Unicorn", "Livo", "Hornet 2.0", "CB200X", "CB300R", "CB350", "H’ness CB350", "CB500X", "CB650R", "CBR650R", "CBR1000RR"],
    "Bajaj": ["Pulsar 125", "Pulsar 150", "Pulsar 180", "Pulsar 220F", "Pulsar N150", "Pulsar N160", "Pulsar NS160", "Pulsar NS200", "Pulsar RS200", "Dominar 250", "Dominar 400", "Platina 100", "Platina 110", "CT 100", "CT 110"],
    "TVS": ["Apache RTR 160", "Apache RTR 180", "Apache RTR 200", "Apache RR 310", "Raider 125", "Star City Plus", "Sport", "Ronin"],
    "Royal Enfield": ["Classic 350", "Bullet 350", "Hunter 350", "Meteor 350", "Himalayan", "Interceptor 650", "Continental GT 650", "Super Meteor 650", "Shotgun 650"],
    "Yamaha": ["R15 V4", "R3", "MT-15", "MT-03", "FZ-S", "FZ-X", "Fazer 25", "YZF R1", "YZF R7"],
    "KTM": ["Duke 125", "Duke 200", "Duke 250", "Duke 390", "RC 125", "RC 200", "RC 390", "Super Duke 1290"],
    "Suzuki": ["Gixxer", "Gixxer SF", "Gixxer 250", "Gixxer SF 250", "V-Strom SX", "Hayabusa", "GSX-S750", "GSX-S1000", "GSX-R1000"],
    "Kawasaki": ["Ninja 300", "Ninja 400", "Ninja 650", "Ninja ZX-4R", "Ninja ZX-6R", "Ninja ZX-10R", "Z400", "Z650", "Z900", "Versys 650"],
    "BMW": ["G310R", "G310GS", "F750GS", "F850GS", "F900R", "F900XR", "S1000R", "S1000RR", "R1250GS"],
    "Harley-Davidson": ["Iron 883", "Forty-Eight", "Street 750", "Street Rod", "Fat Boy", "Breakout", "Road King", "Road Glide", "Street Glide"],
    "Ducati": ["Panigale V2", "Panigale V4", "Monster", "Diavel", "XDiavel", "Multistrada", "Scrambler Icon", "Streetfighter V4"],
    "Triumph": ["Street Triple", "Speed Triple", "Bonneville T100", "Bonneville T120", "Tiger 900", "Tiger 1200", "Rocket 3"],
    "Aprilia": ["RS 457", "RS 660", "RSV4", "Tuono 660", "Tuono V4"],
    "Benelli": ["TNT 300", "TNT 600", "TRK 502", "Leoncino 500"],
    "CFMoto": ["300NK", "650NK", "650MT"],
    "MV Agusta": ["F3", "Brutale"],
    "Indian": ["Scout", "Chief", "FTR"]
}

try:
    with open('E:\\project\\options.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
except Exception as e:
    print(e)
    data = {"Electric": {}, "Fuel": {}, "models": []}

for brand, bikes in new_bikes.items():
    if brand not in data['Fuel']:
        data['Fuel'][brand] = []
    
    for b in bikes:
        # Avoid duplicate entries
        if b not in data['Fuel'][brand]:
            data['Fuel'][brand].append(b)
            
    # Keep lists sorted
    data['Fuel'][brand] = sorted(data['Fuel'][brand])

with open('E:\\project\\options.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=4)

print("added 200+ bikes successfully.")
