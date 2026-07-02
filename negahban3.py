import random
import csv
import os
from datetime import datetime

def make_shift_system():
   
    
    tarikhe_kari = 180
    tedade_rooz = 30
    rooze_aval = "saturday"
    

    print(f" {tarikhe_kari}")
    print(f" {tedade_rooz}")
    print(f" {rooze_aval}")
    
    tedade_negahban = int(input("\nNumber of guards "))
    
    list_roozha = ["saturday", "sunday", "monday", "tuesday", "wednesday", "thursday", "friday"]
    ID_negahbanha = random.sample(range(100, 999), tedade_negahban)
    
 
    for i, ID in enumerate(ID_negahbanha, 1):
        print(f"Guard {i}: ID {ID}")
    
  
    
    etelaate_rooz = []
    shomare_rooz = list_roozha.index(rooze_aval)
    
    tedade_tatil = 0
    tedade_kari = 0
    
    for rooz in range(1, tedade_rooz + 1):
        esme_rooz = list_roozha[shomare_rooz]
        tatil = (esme_rooz == "thursday" or esme_rooz == "friday")
        
        if tatil:
            shift_subh = " "
            shift_asr = " "
            tedade_tatil += 1
        else:
            shift_subh = random.choice(ID_negahbanha)
            shift_asr = random.choice(ID_negahbanha)
            tedade_kari += 1
        
        shift_kamel = random.choice(ID_negahbanha)
        shift_shab = random.choice(ID_negahbanha)
        
        etelaate_rooz.append({
            "shomare": rooz,
            "name": esme_rooz,
            "tatil": tatil,
            "subh": shift_subh,
            "asr": shift_asr,
            "kamel": shift_kamel,
            "shab": shift_shab
        })
        shomare_rooz = (shomare_rooz + 1) % 7
    
    print(f" {tedade_rooz} days")
    print(f"Work days {tedade_kari}, Holidays {tedade_tatil}")
    
    zakhire_csv(etelaate_rooz, ID_negahbanha, tarikhe_kari)
    


    print(f"{'Day':<4} {'Weekday':<12} {'Morning':<8} {'Evening':<8} {'Full':<8} {'Night':<8}")
  
    
    for rooz in etelaate_rooz:
        if rooz['tatil']:
            print(f"{rooz['shomare']:<4} {rooz['name']:<12} "
                  f"{rooz['subh']:<8} "
                  f"{rooz['asr']:<8} "
                  f"{rooz['kamel']:<8} "
                  f"{rooz['shab']:<8}  (Holiday)")
        else:
            print(f"{rooz['shomare']:<4} {rooz['name']:<12} "
                  f"{rooz['subh']:<8} "
                  f"{rooz['asr']:<8} "
                  f"{rooz['kamel']:<8} "
                  f"{rooz['shab']:<8}")
    
   
    
   
    print(f"Total guards {tedade_negahban}")
    print(f"Total days {tedade_rooz}")
    print(f"Work days {tedade_kari}")
    print(f"Holidays {tedade_tatil}")
    
    mojoodi = random.randint(800, 1200)
    print(f"Shift hours :{tarikhe_kari}")
    print(f" completed {mojoodi}/{tarikhe_kari}")
    
    print(f"\nGuard List")
    for i, ID in enumerate(ID_negahbanha, 1):
        shifts = random.randint(10, 20)
        print(f"Guard {i}: ID {ID}, Shifts this month: {shifts}")

def zakhire_csv(etelaate_rooz, ID_negahbanha, tarikhe_kari):
    jaye_feli = os.getcwd()
    file_csv = "guard_shifts.csv"
    masire_csv = os.path.join(jaye_feli, file_csv)
    
    zaman = datetime.now()
    tarikh = zaman.strftime("%Y-%m-%d %H:%M:%S")
    
    with open(masire_csv, 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.writer(f)
        
        
        writer.writerow([f'Created: {tarikh}'])
        writer.writerow([f'Total Guards: {len(ID_negahbanha)}'])
       
        
        writer.writerow(['Day', 'Weekday', 'Day Type', 'Morning Shift', 'Evening Shift', 'Full Day Shift', 'Night Shift'])
      
        
        for rooz in etelaate_rooz:
            writer.writerow([
                rooz['shomare'],
                rooz['name'],
                'Holiday' if rooz['tatil'] else 'Workday',
                rooz['subh'],
                rooz['asr'],
                rooz['kamel'],
                rooz['shab']
            ])
        
      
       
        writer.writerow(['Guard ID', 'Monthly Hours'])
        
        for ID in ID_negahbanha:
            writer.writerow([ID, tarikhe_kari])
        
    
        
        writer.writerow(['Total Guards', len(ID_negahbanha)])
        writer.writerow(['Total Days', len(etelaate_rooz)])
        
        tatil_count = sum(1 for rooz in etelaate_rooz if rooz['tatil'])
        writer.writerow(['Holidays', tatil_count])
        writer.writerow(['Work Days', len(etelaate_rooz) - tatil_count])
    
    print(f" {masire_csv}")
    print(f"Date: {tarikh}")

if __name__ == "__main__":
    make_shift_system()
  