# -*- coding: utf-8 -*-

'''
BSD 3-Clause License
Copyright (c) 2021, Mike Bromberek
All rights reserved.
'''

import re

def isFloat(val):
    float_regex = re.compile(r"^[-+]?(?:\b[0-9]+(?:\.[0-9]*)?|\.[0-9]+\b)(?:[eE][-+]?[0-9]+\b)?$").match

    if float_regex(val):
        return True
    else:
        return False

def to_int(value, default=0):
    try:
        return int(value)
    except (ValueError, TypeError):
        return default