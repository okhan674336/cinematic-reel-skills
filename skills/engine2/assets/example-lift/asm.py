"""Join core, scenes, people, shots and the kit's text layer into film.html. usage: asm.py WIDTH HEIGHT MSAA [shots.js]
shots.js is made here from head.js (helpers) + body.js (the shots), so edit body.js, never shots.js."""
import sys,os,base
from base import read
if len(sys.argv)<5 and os.path.exists('body.js'):base.write('shots.js',read('head.js')+read('body.js'))
W,H,MS=sys.argv[1:4];sh=sys.argv[4] if len(sys.argv)>4 else 'shots.js'
run=read('film.js').replace('@@OVERLAY@@',read('kit/text.js')+read('overlay.js')).replace('@@SHOTS@@',read(sh)).replace('@W@',W).replace('@H@',H).replace('@MS@',MS)
base.write('film.html','''<!DOCTYPE html><meta charset=utf-8><title>film</title><style>@font-face{font-family:Poppins;font-weight:700;src:url(Poppins-Bold.ttf)}@font-face{font-family:Poppins;font-weight:500;src:url(Poppins-Medium.ttf)}body{margin:0;background:#000}canvas{display:block}</style><canvas id="c"></canvas>
<script type="importmap">{"imports":{"three":"/lib/package/build/three.module.js","three/addons/":"/lib/package/examples/jsm/"}}</script>
<script type="module">
import * as THREE from 'three';import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';import * as SkeletonUtils from 'three/addons/utils/SkeletonUtils.js';import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';import {RGBELoader} from 'three/addons/loaders/RGBELoader.js';
const $=i=>document.getElementById(i);
'''+read('core.js')+read('scenes.js')+run+'</script>')
