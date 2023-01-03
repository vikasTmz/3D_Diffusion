import bpy

control_points = []

for p in bpy.context.object.data.splines.active.points:
	control_points.append([p.co[0]/10,p.co[1]/10,p.co[2]/10,p.co[3]])

print(control_points)


obj = bpy.data.objects['SurfSphere']
mesh = obj.data
print(mesh.vertices)