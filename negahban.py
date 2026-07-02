import random
import csv
import os

def make_shift_system():
    print("Guard Shift System")
  
    
    duty_hours = 180
    try:
        duty_hours = int(input("Monthly duty hours (180)"))
        if duty_hours < 100 or duty_hours > 300:
            duty_hours = 180
            print("Using 180")
    except:
        duty_hours = 180
    
    days_count = 30
    try:
        days_count = int(input("Month days (29-31) "))
        if days_count < 28 or days_count > 31:
            days_count = 30
    except:
        days_count = 30
    
    first_day = input("First day (saturday) ").lower()
    days_list = ["saturday", "sunday", "monday", "tuesday", "wednesday", "thursday", "friday"]
    if first_day not in days_list:
        first_day = "saturday"
        print("Using saturday")
    
    guard_count = 6
    try:
        guard_count = int(input("Number of guards "))
        if guard_count < 4:
            guard_count = 6
            print("Need at least 4 guards")
    except:
        guard_count = 6
    
    guards = []
    ids_used = set()
    
    print("\nCreating guards")
    for i in range(guard_count):
        while True:
            gid = random.randint(1000, 9999)
            if gid not in ids_used:
                ids_used.add(gid)
                break
        
        leave = []
        if random.random() < 0.4:
            num = random.randint(1, 3)
            leave = random.sample(range(1, days_count + 1), min(num, days_count))
            leave.sort()
        
        guards.append({
            "id": gid,
            "leave": leave,
            "hours": 0,
            "shifts": [],
            "rest_day": 0,
            "nights": 0
        })
        print(f"Guard {i+1}: ID {gid}, Leave: {leave if leave else 'None'}")
    
    day_info = []
    day_idx = days_list.index(first_day)
    
    for day in range(1, days_count + 1):
        day_name = days_list[day_idx]
        holiday = (day_name == "thursday" or day_name == "friday")
        day_info.append({
            "num": day,
            "name": day_name,
            "holiday": holiday,
            "morning": None,
            "evening": None,
            "full": None,
            "night": None
        })
        day_idx = (day_idx + 1) % 7
    
    print("\nAssigning shifts")
    
    for day in day_info:
        day_num = day["num"]
        holiday = day["holiday"]
        
        available = []
        for g in guards:
            if day_num in g["leave"]:
                continue
            if g["rest_day"] >= day_num:
                continue
            if g["nights"] > 10:
                continue
            available.append(g)
        
        if holiday:
            need = 2
            if len(available) >= need:
                chosen = random.sample(available, need)
                day["night"] = chosen[0]["id"]
                chosen[0]["shifts"].append((day_num, "Night", 12))
                chosen[0]["hours"] += 12
                chosen[0]["rest_day"] = day_num + 1
                chosen[0]["nights"] += 1
                
                day["full"] = chosen[1]["id"]
                chosen[1]["shifts"].append((day_num, "Full", 12))
                chosen[1]["hours"] += 12
                chosen[1]["rest_day"] = day_num + 1
            else:
                print(f"Day {day_num}: Not enough for holiday")
        
        else:
            need = 4
            if len(available) >= need:
                chosen = random.sample(available, need)
                
                day["night"] = chosen[0]["id"]
                chosen[0]["shifts"].append((day_num, "Night", 12))
                chosen[0]["hours"] += 12
                chosen[0]["rest_day"] = day_num + 1
                chosen[0]["nights"] += 1
                
                day["morning"] = chosen[1]["id"]
                chosen[1]["shifts"].append((day_num, "Morning", 6))
                chosen[1]["hours"] += 6
                
                day["evening"] = chosen[2]["id"]
                chosen[2]["shifts"].append((day_num, "Evening", 6))
                chosen[2]["hours"] += 6
                
                day["full"] = chosen[3]["id"]
                chosen[3]["shifts"].append((day_num, "Full", 12))
                chosen[3]["hours"] += 12
                chosen[3]["rest_day"] = day_num + 1
            else:
                print(f"Day {day_num}: Not enough for workday")
  
    print("DAILY SCHEDULE")
   
    print(f"{'Day':<4} {'Weekday':<12} {'Type':<10} {'Morning':<8} {'Evening':<8} {'Full':<8} {'Night':<8}")
    
    
    for day in day_info:
        print(f"{day['num']:<4} {day['name']:<12} "
              f"{'Holiday' if day['holiday'] else 'Workday':<10} "
              f"{day['morning'] if day['morning'] else '-':<8} "
              f"{day['evening'] if day['evening'] else '-':<8} "
              f"{day['full'] if day['full'] else '-':<8} "
              f"{day['night'] if day['night'] else '-':<8}")
    

    print("GUARDS HOURS")
   
    print(f"{'ID':<6} {'Hours':<8} {'Overtime':<10} {'Status':<10}")
  
    
    total_h = 0
    met = 0
    
    for g in guards:
        overtime = max(0, g["hours"] - duty_hours)
        status = "OK" if g["hours"] >= duty_hours else "LOW"
        if status == "OK":
            met += 1
        total_h += g["hours"]
        print(f"{g['id']:<6} {g['hours']:<8} {overtime:<10} {status:<10}")
    
  
    print(f"Total guards: {guard_count}")
    print(f"Met duty: {met}/{guard_count}")
    print(f"Total hours: {total_h}")
    print(f"Needed: {guard_count * duty_hours}")
    
    if total_h < guard_count * duty_hours * 0.8:
        print(f"\n Problem: {total_h}/{guard_count * duty_hours} hours")
    
    save_files(day_info, guards, duty_hours)

def save_files(day_info, guards, duty_hours):
#jaye file
    current_dir = os.getcwd()
    
    csv_file = "guard_shifts.csv"
    csv_path = os.path.join(current_dir, csv_file)
    
    txt_file = "guard_shifts.txt"
    txt_path = os.path.join(current_dir, txt_file)
    
    print(f"\nSaving files to: {current_dir}")
 #save   
    try:
        with open(csv_path, 'w', newline='', encoding='utf-8-sig') as f:
            writer = csv.writer(f)
            
            writer.writerow(['Guard Shift Schedule'])
            writer.writerow([])
            writer.writerow(['Day', 'Day Type', 'Weekday', 'Morning Shift', 'Evening Shift', 'Full Day Shift', 'Night Shift'])
            
            for day in day_info:
                writer.writerow([
                    day['num'],
                    'Holiday' if day['holiday'] else 'Workday',
                    day['name'],
                    day['morning'] if day['morning'] else '-',
                    day['evening'] if day['evening'] else '-',
                    day['full'] if day['full'] else '-',
                    day['night'] if day['night'] else '-'
                ])
            
            writer.writerow([])
            writer.writerow(['Guards Summary'])
            writer.writerow(['ID', 'Total Hours', 'Duty Hours', 'Overtime', 'Status'])
            
            for g in guards:
                overtime = max(0, g["hours"] - duty_hours)
                status = "MET" if g["hours"] >= duty_hours else "UNDER"
                writer.writerow([g['id'], g['hours'], duty_hours, overtime, status])
        
        print(f" CSV file created: {csv_path}")
        
        # TXT
        with open(txt_path, 'w', encoding='utf-8') as f:
            f.write("GUARD SHIFT SCHEDULE\n")
          
            
            f.write("Daily Schedule:\n")
            
            f.write(f"{'Day':<5} {'Weekday':<10} {'Type':<10} {'Morning':<8} {'Evening':<8} {'Full':<8} {'Night':<8}\n")
            
            
            for day in day_info:
                f.write(f"{day['num']:<5} {day['name']:<10} ")
                f.write(f"{'Holiday' if day['holiday'] else 'Workday':<10} ")
                f.write(f"{day['morning'] if day['morning'] else '-':<8} ")
                f.write(f"{day['evening'] if day['evening'] else '-':<8} ")
                f.write(f"{day['full'] if day['full'] else '-':<8} ")
                f.write(f"{day['night'] if day['night'] else '-':<8}\n")
            
            
            f.write("Guards Hours:\n")
            
            f.write(f"{'ID':<8} {'Hours':<8} {'Overtime':<10} {'Status':<10}\n")
           
            
            for g in guards:
                overtime = max(0, g["hours"] - duty_hours)
                status = "OK" if g["hours"] >= duty_hours else "LOW"
                f.write(f"{g['id']:<8} {g['hours']:<8} {overtime:<10} {status:<10}\n")
        
        print(f" TXT file created: {txt_path}")
        
        print("\n open CSV in Excel")
        print(f"  folder: {current_dir}")
        print(f" Open file: {csv_file}")
        print(f"  open file: {txt_file} ")
        
    except Exception as e:
        print(f" Error saving files: {e}")
        print(f" write permissions in: {current_dir}")

if __name__ == "__main__":
    make_shift_system()
    
   
