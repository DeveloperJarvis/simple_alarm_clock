# --------------------------------------------------
# -*- Python -*- Compatibility Header
#
# Copyright (C) 2023 Developer Jarvis (Pen Name)
#
# This file is part of the simple_alarm_clock Library. This library is free
# software; you can redistribute it and/or modify it under the
# terms of the GNU General Public License as published by the
# Free Software Foundation; either version 3, or (at your option)
# any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program. If not, see <https://www.gnu.org/licenses/>.
#
# SPDX-License-Identifier: GPL-3.0-or-later
#
# simple_alarm_clock - Rings at a set time with sound
#                   Skills: Datetime, OS operations
#
# Author: Developer Jarvis (Pen Name)
# Contact: https://github.com/DeveloperJarvis
#
# --------------------------------------------------

# --------------------------------------------------
# simple_alarm_clock MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import os
"""
error:
pygame.error: WASAPI can't initialize audio client:
         A device attached to the system is not functioning.
"""
# force SDL to use DirectSound instead of WASAPI
os.environ["SDL_AUDIODRIVER"] = "directsound"
import datetime
import time
import pygame

TIME_FORMAT = "%H:%M"

# --------------------------------------------------
# 1. User Input
# --------------------------------------------------
class UserInputError(Exception):
    """For custom user input errors."""
    pass


class UserInput:
    @staticmethod
    def alarm_time_input(user_input, TIME_FORMAT=TIME_FORMAT):
        # Validate user input for alarm time
        if not user_input or user_input == "":
            raise UserInputError("User input cannot be empty.")

        # Validate time format (HH:MM)
        try:
            datetime.datetime.strptime(user_input, TIME_FORMAT)
        except ValueError:
            raise UserInputError(
                f"Invalid time format. Please use {TIME_FORMAT}"
            )
        
        return user_input   # Return the validated time
        

# --------------------------------------------------
# 2. Alarm timer
# --------------------------------------------------
class AlarmTimerError(Exception):
    """For custom alarm timer errors."""
    pass

class AlarmTimer:
    def __init(self):
        self.set_alarm_time = None
    
    def set_alarm(self, alarm_time):
        """Set the alarm time."""
        self.set_alarm_time = datetime.datetime.strptime(
            alarm_time, TIME_FORMAT
        )

    def get_current_time(self):
        """Returns current time in HH:MM format."""
        return datetime.datetime.now().time().strftime(
            TIME_FORMAT
            )
    
    def compare_time(self):
        """Compare current time with alarm time."""
        current_time = self.get_current_time()
        return current_time == self.set_alarm_time.strftime(
            TIME_FORMAT
        )
    
    def wait_for_alarm(self):
        """Keep checking the time unitl it matches the alarm."""
        print("Waiting for the alarm time...")
        while True:
            if self.compare_time():
                return True # Alarm time reached
            time.sleep(1)   # Check every 1 second


# --------------------------------------------------
# 3. Sound notification
# --------------------------------------------------
class SoundNotification:
    def __init__(self, sound_file):
        if not os.path.exists(sound_file):
            raise FileNotFoundError(
                f"Sound file '{sound_file}' not found."
            )
        pygame.mixer.init()
        self.sound_file = sound_file

    def play_alarm_sound(self):
        """Play the sound when alarm time is reached."""
        pygame.mixer.music.load(self.sound_file)
        pygame.mixer.music.play(loops=-1)    # loop until stopped
        print("Alarm started")

    def stop_alarm_sound(self):
        """Sound the alarm sound manually."""
        pygame.mixer.music.stop()
        print("Alarm stopped")


# --------------------------------------------------
# Main Program
# --------------------------------------------------
class SimpleAlarmClock:
    def __init__(self):
        self.alarm_timer = AlarmTimer()
        sound_file = "alarm_fixed.wav"
        self.alarm = SoundNotification(sound_file)
    
    def run(self):
        # Step1: Get user input for alarm time
        alarm_time_input = input(
            "Enter the alarm time (HH:MM): "
        )
        try:
            alarm_time = UserInput.alarm_time_input(
                alarm_time_input
            )
            self.alarm_timer.set_alarm(alarm_time)
        except UserInputError as e:
            print(e)
            return
        
        # Step 2: Wait for alarm time
        alarm_triggered = self.alarm_timer.wait_for_alarm()

        if alarm_triggered:
            # Step 3: Play alarm sound
            try:
                self.alarm.play_alarm_sound()

                time.sleep(5)   # alarm ring for 5 seconds
                self.alarm.stop_alarm_sound()
            except FileNotFoundError as e:
                print(e)
            except Exception as e:
                print(f"Error playing sound {e}")
        else:
            print("Error: Alarm timer malfunction.")


# --------------------------------------------------
# Running the program
# --------------------------------------------------
if __name__ == "__main__":
    alarm_clock = SimpleAlarmClock()
    alarm_clock.run()
