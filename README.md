# Simple Alarm Clock

A simple Python-based alarm clock that allows users to set an alarm time, waits until the specified time, and then rings with a sound notification.

## Features

- **Set Alarm Time:** Allows the user to set the alarm time in `HH:MM` format.
- **Sound Notification:** Plays a sound when the alarm time is reached.
- **DateTime Handling:** Uses Python's `datetime` library to manage and compare times.
- **Cross-platform:** Compatible with any system that has Python installed.

## Installation

### Prerequisites

- Python 3.x (Ensure Python is installed on your system).
- Required Python libraries (for sound notifications).

### Installation Steps

1. Clone this repository or download the source code:

   ```sh
   git clone https://github.com/DeveloperJarvis/simple_alarm_clock.git
   cd simple_alarm_clock
   ```

2. (Optional) Create a virtual environment for the project:

   ```sh
   python -m venv venv
   source venv/bin/activate    # On Windows, use `venv\Scripts\activate`
   ```

3. Install required dependencies:

   ```sh
   pip install -r requirements.txt
   ```

4. Ensure you have a sound file ready for the alarm notification (e.g., `alarm_sound.mp3` or `alarm_sound.wav`) in the project directory.

## Usage

1. **Running the Alarm Clock:**

   To run the alarm clock, execute the following command in your terminal:

   ```sh
   python alarm_clock.py
   ```

2. **Set the Alarm:**

   You will be prompted to input the alarm time in the `HH:MM` format (e.g., `07:30` for 7:30 AM).

   Example:

   ```sh
   Please set the alarm time (HH:MM): 07:30
   ```

3. **Wait for the Alarm:**

   The program will continuously monitor the current time and compare it with your set alarm time. Once the time is reached, the alarm sound will play.

4. **Stop the Alarm:**

   The alarm will continue playing until it is manually stopped or it reaches the predefined duration.

## Libraries Used

- `datetime`: For handling time operations and comparisons.
- `time`: For waiting and creating time intervals.
- `playsound`: A simple library to play sound on the system.
- `os`: For basic OS operations (such as checking system resources or running external commands).

## Example:

```sh
$ python alarm_clock.py
Please set the alarm time (HH:MM): 07:30
Waiting for the alarm to ring...
```

Once the system time matches the set alarm time (`07:30` in this case), the alarm sound will play.

## License

This project is licensed under the terms of the [GNU General Public License 3.0](https://www.gnu.org/licenses/gpl-3.0.html).

## Contact

- **Author:** Developer Jarvis (Pen Name)
- **GitHub:** [https://github.com/DeveloperJarvis](https://github.com/DeveloperJarvis)
