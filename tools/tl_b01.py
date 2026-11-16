#!/usr/bin/env python3
"""Bank 01: character profiles (pause menu -> Profile; table 01:4BF6, code 0x3907). Run to regenerate translation/b01.txt."""
from tl_tool import write_bank

TL = {   # one page (3 rows, row 3 <= 11): the profile screen shows a single page
'01:4C0A': "{FB 1D}T. Kosaka\nChairman of\nJapanesque",
'01:4C25': "{FB 2B}Sosuke Sakai\nEngineer and\nright hand",
'01:4C41': "{FB 23}Mika Yamate\nPresident of\ntrade firm",
'01:4C5A': "{FB 20}Yoichi Saeki\nYamate's\nsecretary",
'01:4C6D': "{FB 17}Kyoko Hikari\nPopular\nactress",
'01:4C81': "{FB 1A}M. Kodama\nHikari's\nmanager",
'01:4C97': "{FB 15}Junko Nitta\nKosaka's\ngrandchild",
'01:4CB1': "{FB 12}T. Nogami\nJunko's\nboyfriend",
'01:4CCB': "{FB 28}Seiji Nakao\nKosaka's\ndoctor",
'01:4CDF': "{FB 26}Keiko Nakao\nWife of\nDr. Nakao",
}

if __name__ == '__main__':
    write_bank(0x01, TL)
