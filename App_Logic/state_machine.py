# Copyright 2026 RainmeoX-ZeYu. All rights reserved.
# Licensed under the Apache License, Version 2.0.

STATE_IDLE = 'idle'
STATE_DETECTING = 'detecting'
STATE_SENDING = 'sending'

_current_state = STATE_IDLE

def get_state():
    global _current_state
    return _current_state

def set_state(state):
    global _current_state
    if state in [STATE_IDLE, STATE_DETECTING, STATE_SENDING]:
        _current_state = state
        return True
    return False

def is_idle():
    return _current_state == STATE_IDLE

def is_detecting():
    return _current_state == STATE_DETECTING

def is_sending():
    return _current_state == STATE_SENDING