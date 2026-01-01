# **Low-Level Design (LLD)** of a **Simple Alarm Clock**

### 1. **Overview:**

The alarm clock will:

- Allow the user to set an alarm time.
- Wait until the set time is reached.
- Play a sound or make a notification at the specified time.

### 2. **Functional Requirements:**

- **Set Alarm Time:** User specifies a time (e.g., 7:00 AM).
- **Wait Until Alarm Time:** The system continuously checks the current time and compares it with the alarm time.
- **Sound Notification:** At the specified alarm time, a sound is played (or a message is displayed if sound is not available).

### 3. **Non-Functional Requirements:**

- **Minimal Resource Usage:** The alarm should not consume unnecessary system resources.
- **Reliability:** The alarm should trigger exactly at the set time.

### 4. **Components of the System:**

#### a. **User Input:**

- **Alarm Time Input:** User provides an input for the alarm time (e.g., 7:00 AM). This can be a text input in a specific format (HH:MM).

#### b. **Alarm Timer:**

- **Current Time:** The system needs to keep track of the current system time.
- **Compare Time:** The alarm clock compares the current system time with the user-set alarm time at regular intervals.

#### c. **Sound Notification:**

- **Sound File:** A file (e.g., `.mp3`, `.wav`) is played once the alarm time is reached.
- **Playing Sound:** The system uses an external library (e.g., `playsound`, `pygame`, or `sounddevice`) to play the sound.

### 5. **Modules and Libraries Involved:**

- **`datetime`:** To handle time operations and compare the current time with the set alarm time.
- **`time`:** To create delays and loop until the alarm time is reached.
- **`os` or `playsound`:** To play the alarm sound once the time is reached.

### 6. **Detailed Flow and Architecture:**

#### a. **User Input (Setting the Alarm):**

- User is prompted to input the alarm time.
- Input is validated to ensure it’s in the correct format (HH:MM).

  - Example: `7:00` or `07:00` for 7 AM.

#### b. **Waiting for the Alarm:**

- The system continuously checks the current system time and compares it with the alarm time.
- This can be done by:

  - Getting the current system time using `datetime.now()`.
  - Comparing the current time to the user-set alarm time (in the same format, i.e., `HH:MM`).

#### c. **Time Comparison Logic:**

- **Looping:**

  - A loop will run, checking the current system time against the set alarm time.
  - The system will wait for a small time interval (e.g., 1 second) before checking the time again. This can be done using `time.sleep(1)` to avoid excessive CPU usage.

#### d. **Triggering the Sound:**

- Once the current time matches the alarm time:

  - **Play Sound:** The alarm sound is triggered using an external library.
  - The sound can be a simple "beep" or a song file that will play for a set duration.

#### e. **Stopping the Sound (Optional):**

- A function may be needed to stop the sound manually if the user dismisses the alarm or if the sound reaches a specified duration.

### 7. **Sequence of Operations:**

1. **Start the Program:**

   - Prompt the user to enter the alarm time (e.g., `07:00`).
   - Validate the format of the time.

2. **Monitor Time:**

   - Get the current system time.
   - Continuously compare the current time with the user-set alarm time (every 1 second).

3. **Alarm Triggers:**

   - If the current time matches the alarm time:

     - Trigger the sound or notification.
     - Keep playing the sound until the user dismisses or it automatically stops.

4. **End the Program:**

   - If the alarm is stopped manually, exit the program or return to the main menu.

### 8. **Error Handling:**

- **Invalid Time Format:** If the user inputs an invalid time (not in `HH:MM` format), the program should ask them to input the time again.
- **Sound Not Found:** If the system cannot find the alarm sound file, it should provide an appropriate error message.

### 9. **UML-like Diagram (Text Version):**

```
+--------------------------------+
|         AlarmClock             |
+--------------------------------+
| - set_alarm_time: str          |
| - alarm_sound: str             |
+--------------------------------+
| + set_alarm()                  |
| + wait_for_alarm()             |
| + play_alarm_sound()           |
| + validate_time_format()       |
| + stop_alarm_sound()           |
+--------------------------------+
        |
        | uses
        v
+-------------------+
|    TimeHandler    |
+-------------------+
| + get_current_time()  |
| + compare_time()      |
+-------------------+
        |
        | triggers
        v
+--------------------+
|   SoundPlayer      |
+--------------------+
| + play_sound()     |
| + stop_sound()     |
+--------------------+
```

### 10. **Data Flow:**

1. **User provides alarm time** → **AlarmClock sets alarm**.
2. **Current time is monitored** → **AlarmClock compares current time with set time**.
3. **Once time matches, sound is played** → **SoundPlayer triggers sound**.

---

### Conclusion:

The Simple Alarm Clock in Python involves basic time handling, system time comparison, and sound playback. The flow involves user interaction for setting the alarm time, continuously comparing system time, and triggering sound or notification at the appropriate time.
