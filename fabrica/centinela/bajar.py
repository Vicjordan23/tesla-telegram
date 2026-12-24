"""Descarga los modelos (Objaverse/Sketchfab, CC BY 4.0) y texturas (Poly Haven, CC0). Autores en LEEME.md."""
import os,urllib.request
W=os.environ.get('CENT_W','/home/user/w/')
HF='https://huggingface.co/datasets/allenai/objaverse/resolve/main/glbs/';PH='https://dl.polyhaven.org/file/ph-assets/Textures/jpg/1k/'
L={'obj/a682b18f.glb':HF+'000-009/a682b18feb8243eaa3c83035216b5c02.glb','obj/5d6c6d19.glb':HF+'000-080/5d6c6d1918b64f75b76f321e8bc7a0ee.glb',
 'obj/00dfee50.glb':HF+'000-000/00dfee50afad4153880d3a04d9a040aa.glb','obj/5ef9b845.glb':HF+'000-119/5ef9b845aaf44203b6d04e2c677e444f.glb',
 'tex/snow_02_Diffuse.jpg':PH+'snow_02/snow_02_diff_1k.jpg','tex/snow_02_Rough.jpg':PH+'snow_02/snow_02_rough_1k.jpg','tex/snow_02_nor_gl.jpg':PH+'snow_02/snow_02_nor_gl_1k.jpg',
 'tex/brick_wall_001_Diffuse.jpg':PH+'brick_wall_001/brick_wall_001_diffuse_1k.jpg','tex/brick_wall_001_Rough.jpg':PH+'brick_wall_001/brick_wall_001_rough_1k.jpg','tex/brick_wall_001_nor_gl.jpg':PH+'brick_wall_001/brick_wall_001_nor_gl_1k.jpg'}
for d in('obj','tex','bl'):os.makedirs(W+d,exist_ok=True)
for r,u in L.items():
    if not os.path.exists(W+r):open(W+r,'wb').write(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=180).read())
