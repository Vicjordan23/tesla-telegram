"""bocas.py <reel>: calcula bocas_<reel>.json a partir de las voces"""
import sys, json, re, os
import voces
n = sys.argv[1]; src = open(os.path.dirname(os.path.abspath(__file__)) + f'/{n}.py').read(); d = {}
exec('\n'.join(re.findall(r'^(?:DUR = .*|LINEAS = \[(?:.|\n)*?\)\]$)', src, re.M)), d)
json.dump(voces.apertura(d['LINEAS'], d['DUR']), open(os.path.dirname(os.path.abspath(__file__)) + f'/bocas_{n}.json', 'w'), separators=(',', ':'))
