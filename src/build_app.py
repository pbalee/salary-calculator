#!/usr/bin/env python3
"""Összerakja az alkalmazást: src.html + calc.js + data3.json -> app/src/main/assets/index.html
(a verziószámot – __APPVER__ – a GitHub Actions írja be kiadáskor)."""
import os
H = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: open(os.path.join(H, f), encoding='utf-8').read()
out = rd('src.html').replace('/*CALC*/', rd('calc.js')).replace('/*DATA*/', rd('data3.json'))
dst = os.path.join(H, '..', 'app', 'src', 'main', 'assets', 'index.html')
open(dst, 'w', encoding='utf-8').write(out)
print('kész:', os.path.normpath(dst))
