import bpy as b,sys,json,math,os
from pathlib import Path
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
root,out=[Path(x).resolve() for x in sys.argv[sys.argv.index('--')+1:][:2]]
out.mkdir(exist_ok=True,parents=True)
results=[]
for j in range(1,7):
 n=f'SH0{j}0'
 b.ops.wm.open_mainfile(filepath=str(root/'01_project'/(n+'.blend')))
 s=b.context.scene;r=s.render;c=s.rigidbody_world.point_cache
 assert (s.frame_start,s.frame_end,r.fps,r.fps_base)==(1,240,24,1)
 assert (r.resolution_x,r.resolution_y,r.resolution_percentage)==(1920,1080,100)
 assert r.engine=='CYCLES' and s.cycles.samples==10 and s.cycles.use_denoising
 assert r.image_settings.file_format=='PNG' and r.image_settings.color_mode=='RGB' and r.image_settings.color_depth=='16'
 assert Path(b.path.abspath(r.filepath)).resolve()==root/'04_render'/n
 assert s.view_settings.view_transform=='AgX' and s.view_settings.look=='AgX - Medium High Contrast'
 assert not list(b.utils.blend_paths(absolute=True))
 assert c.is_baked and (c.frame_start,c.frame_end)==(-35,240) and not c.use_disk_cache
 arm=s.objects['LUNORA | controls'];pad=s.objects['Plinth'];lid=s.objects['Cap | hollow celadon'];strip=s.objects['Sweep | strip'];label=s.objects['Signature | curved letters'];cream=s.objects['Cream | silk spiral']
 assert len(arm.pose.bones)==2 and lid.parent_bone=='Lid' and label.parent_bone=='Root' and arm.parent==pad
 assert s.camera.animation_data.action and len([o for o in s.objects if o.type=='LIGHT'])>=4
 edge=1;peak=0;heights=[];angles=[];xs=[];poses=[];low=10;capz=[];tilt=[];tip=max(v.co.z for v in cream.data.vertices)
 rim=max(v.co.x for v in s.objects['Liner | pearl cup'].data.vertices)
 thread=max(math.hypot(p.co.x,p.co.y) for p in s.objects['Thread | helical lip'].data.splines[0].points)+s.objects['Thread | helical lip'].data.bevel_depth
 sleeve=min(math.hypot(v.co.x,v.co.y) for v in lid.data.vertices if v.co.z<1.81)
 assert sleeve-max(thread,rim)>.02
 for f in range(1,241):
  s.frame_set(f);heights.append(pad.matrix_world.translation.z);angles.append(math.degrees(s.objects['Orbit'].rotation_euler.z));xs.append(strip.matrix_world.translation.x)
  poses.append(tuple(round(i,5) for row in s.camera.matrix_world for i in row))
  h=lid.matrix_world.translation.z-cream.matrix_world.translation.z;capz.append(h);peak=max(peak,h)
  low=min(low,1.348+h-1.334,1.876+h-tip)
  assert (label.matrix_world.translation-cream.matrix_world.translation).length<1e-5
  if j==1 or (j==6 and f>=193):
   for i in range(20):
    a=i*math.pi/10
    for z in (0,2.04):
     pt=world_to_camera_view(s,s.camera,Vector((1.513*math.cos(a),1.513*math.sin(a),z)));edge=min(edge,pt.x,1-pt.x,pt.y,1-pt.y)
 assert max(heights)-min(heights)<.001 and low>.009 and len(set(poses))>100,(n,low,len(set(poses)),min(heights),max(heights))
 assert (peak>2.35 if j in [4,5] else peak<.0001)
 if j==1:assert min(b-a for a,b in zip(angles,angles[1:]))>0 and abs(angles[-1]-angles[0]-360)<.001 and edge>.02 and max(abs(a-b) for a,b in zip(poses[0],poses[-1]))<.0001
 if j==6:assert len(set(poses[192:]))==1 and edge>.03
 if j==4:assert min(v-u for u,v in zip(capz,capz[1:]))>-.00001
 if j==5:assert max(v-u for u,v in zip(capz,capz[1:]))<.00001 and abs(capz[-1])<1e-4
 row=dict(shot=n,objects=len(s.objects),bones=[p.name for p in arm.pose.bones],camera=s.camera.name,unique_camera_matrices=len(set(poses)),cache=[c.frame_start,c.frame_end],baked=c.is_baked,stage_z=[min(heights),max(heights)],lid_peak_offset=round(peak,6),lid_return=round(capz[-1],6),min_axial_gap=round(low,6),radial_gap=round(sleeve-max(thread,rim),6),cream_to_ceiling=round(1.876-tip,6),orbit_degrees=round(angles[-1]-angles[0],5),strip_x_1_60_120_180_240=[round(xs[u-1],4) for u in (1,60,120,180,240)],edge_margin=round(edge,5) if j in (1,6) else None,dependencies=list(b.utils.blend_paths()),output=r.filepath.replace(chr(92),'/'))
 results.append(row);print('INSPECTED',row,flush=True)
(out/'scenes.json').write_text(json.dumps(results,indent=2),'utf8')
if 'complete' in sys.argv:
 for n in ['Lunora_60s','Lunora_PNG_Master']:
  project=root/'05_edit'/(n+'.blend')
  assert project.exists()
  b.ops.wm.open_mainfile(filepath=str(project));s=b.context.scene
  assert s.frame_start==1 and s.frame_end==1440 and s.render.fps==24
  assert len(s.sequence_editor.strips)==8
  for st in s.sequence_editor.strips:
   if st.type=='SOUND':
    assert st.frame_final_start==1 and st.frame_final_duration==1440
    paths=[st.sound.filepath]
   else:
    j=int(st.name[2:5])//10
    assert st.frame_final_start==(j-1)*240+1 and st.frame_final_duration==240
    if st.type=='SCENE':
     assert st.scene.camera and st.scene.rigidbody_world.point_cache.is_baked
     paths=[st.scene.library.filepath]
    else:
     assert st.type=='IMAGE' and [el.filename for el in st.elements]==[f'{i:04d}.png' for i in range(1,241)]
     paths=[st.directory+el.filename for el in st.elements]
   for p in paths:
    path=Path(b.path.abspath(p)).resolve()
    assert p.startswith('//') and path.is_relative_to(root) and path.is_file(),(p,path)
  results.append(dict(timeline=n,strips=len(s.sequence_editor.strips),frames=s.frame_end,missing_files=0))
 (out/'projects.json').write_text(json.dumps(results,indent=2),'utf8')
 print('PASS 6 scenes, 2 timelines, 1440 images, 0 missing',flush=True)
