vals = dict()
vals['zзЗ3'] = 'Z'
vals['vвВ'] = 'V'
vals['иИI'] = 'i'

import Quartz
from pynput import keyboard

Work_flag = False

def darwin_intercept(event_type, event):
    if not Work_flag:
      return event
    try:
        length, chars = Quartz.CGEventKeyboardGetUnicodeString(event, 100, None, None)
        # print("working")

        for data in vals.keys():
            if length > 0 and chars in data and vals[data]:
                Quartz.CGEventKeyboardSetUnicodeString(event, 1, vals[data])
                return event
        return event
    except:
        return event

listener = keyboard.Listener(darwin_intercept=darwin_intercept)
