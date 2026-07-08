import pygetwindow as gw
import time
import keyboard
from plyer import notification
import csv
import os
from pynput import keyboard as pynput_keyboard
from pynput import mouse


BlackList = ["YouTube", "Facebook", "Instagram", "Netflix", "Twitter", "Reddit"]
Distraction_limit = 20
overwork_limit = 1800
total_time_spent = {}
threshold = 30


def format_time(seconds):
    hours = int (seconds // 3600)
    minutes = int ((seconds % 3600) // 60)
    seconds = int (seconds % 60)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"

def save_to_csv(app_name,duration_str):
    file_name = "log_zenith.csv"
    file_exists = os.path.isfile(file_name)

    with open(file_name,mode="a",newline="",encoding="utf-8") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Date","Time","Application","Duration"])

        current_date = time.strftime("%Y-%m-%D")
        current_time = time.strftime("%H:%M:%S")
        writer.writerow([current_date,current_time,app_name,duration_str])

def send_dis_alert(app_name):
    notification.notify(
        title = "Zenith Distraction Alert",
        message = f"You have been on {app_name} fow a while.Lest Get Back To work!!",
        app_name = "Zenith Agent",
        timeout = 10
    )

def sen_alert(app_name,duration_str):
    notification.notify(
        title = "Zenith Overwork Alert",
        message = f"You've been on {app_name} for {duration_str}.Time For Stretch!!",
        app_name = "Zenith Agent",
        timeout = 5
    )

def no_moment(app_name,inactivity_time):
    notification.notify(
        title="Zenith Are You There",
        message = f"Hello Are you there!!!!{inactivity_time}",
        app_name = "Zenith Agent",
        timeout = 5
    )
def on_move(x,y):
    global last_activity,idle_sent_alert
    last_activity = time.time()
    idle_sent_alert = False

mouse_listener = mouse.Listener(on_move = on_move)
mouse_listener.start()

def on_press(key):
    global last_activity,idle_sent_alert
    last_activity = time.time()
    idle_sent_alert = False

key_listener = pynput_keyboard.Listener(on_press = on_press)
key_listener.start()

def start_hubstaff():
    print("------Zenith Agent Start--------")
    print("Press [F10] to Start/Stop Tracking")
    print("Press [ESC] to fully close the program")
    global last_activity,idle_sent_alert
    is_tracking = False
    last_window = "Idle"
    alert_trigger = False
    distraction_start_time = None #distraction
    current_Session = 0
    last_check = time.time()
    last_activity = time.time()

    while True:
        now = time.time()
        delta_time = now - last_check
        last_check = now

        if keyboard.is_pressed('f10'):
            is_tracking = not is_tracking
            if is_tracking:
                print("\n Tracking Started!")
            else:
                print(f"\n Tracking Paused.Last session {last_window} time {format_time(current_Session)}s")
            while keyboard.is_pressed('f10'):
                time.sleep(0.1)
        #NO moment Check
        if is_tracking:
            inactivity_time = time.time() - last_activity
            if inactivity_time > threshold and not idle_sent_alert:
                no_moment("User",format_time(inactivity_time))
                idle_sent_alert = True

        if is_tracking:
            current_window = gw.getActiveWindowTitle() or "Idle"
            current_title_lower = current_window.lower()
            current_Session += delta_time
            
            # ---  DISTRACTION CALCULATIONS (Independent) ---
            is_distracted = any(site.lower() in current_title_lower for site in BlackList)
            if is_distracted:
                if distraction_start_time is None:
                    distraction_start_time = time.time()

                dis_duration = time.time() - distraction_start_time
                if dis_duration >  Distraction_limit:
                    send_dis_alert(current_window)
                    distraction_start_time = time.time()
            else:
                distraction_start_time = None

            # Overwork Check (Health)

            if current_Session > overwork_limit and not alert_trigger:
                sen_alert(current_window,format_time(current_Session))
                alert_trigger = True
            
            # --- 3. WINDOW SWITCHING ---
            if current_window != last_window:
                if last_window.strip() and current_Session > 1:
                    reable_time = format_time(current_Session)
                    save_to_csv(last_window,reable_time)
                    total_time_spent[last_window] = total_time_spent.get(last_window,0) + current_Session
                    print(f"--LOG:Spent {reable_time}s on {last_window}")

                current_Session = 0
                last_window = current_window

                alert_trigger = False
                print(f"Now switched to {current_window}")

        if keyboard.is_pressed('esc'):
            print("\n Exiting Program")
            if is_tracking and last_window.strip() and current_Session > 0:
                save_to_csv(last_window,format_time(current_Session))
                total_time_spent[last_window] =total_time_spent.get(last_window,0) + current_Session
            break

        time.sleep(0.1)


    print("\n" + "="*30)
    print("Final Productivity Report")
    print("="*30)

    if total_time_spent:
        most_used = max(total_time_spent,key=total_time_spent.get)
        total_spent = total_time_spent[most_used]

        print(f"Most Used App:  {most_used}")
        print(f"Total Time:{format_time(total_spent)}")

        print("\n Final BreakDown")
        for app,duration in sorted(total_time_spent.items(),key = lambda item:item[1],reverse=True):
            print(f"-{app}:{format_time(duration)}")
    else:
        print("No data Colected")
    print("\n GoodBye")

if __name__ == '__main__':
    start_hubstaff() 