# -*- coding: utf-8 -*-
"""
Created on Sat Dec  5 18:08:17 2026

@author: bryba
"""

#sleep_in

def sleep_in(weekday, vacation):
    return not weekday or vacation


#monkey_trouble

def monkey_trouble(a_smile, b_smile):
    return a_smile == b_smile


#sum_double
def sum_double(a, b):
    if a == b:
        return 2 * (a + b)
    else:
        return a + b


#diff21
def diff21(n):
    if n > 21:
        return 2 * abs(n - 21)
    else:
        return abs(n - 21)




#parrot_trouble
def parrot_trouble(talking, hour):
    return talking and (hour < 7 or hour > 20)