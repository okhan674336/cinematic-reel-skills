# Render techniques

The tools that make the rest of this library visible. Every group belongs to a real thing in life; the technique has no worth without it. The user's own keyword list of 26 December 2026 is included complete. How, when and with which settings: `assets/techniques.txt` and `python3 scripts/real.py find WORDS`. Working code: `assets/kit/realism.js`.

## All techniques: general rules

### Order of work
- **Always first:** PBR materials, true scale, bevel, key light, soft shadows, global illumination, ambient occlusion, contact shadow
- **Then the surface:** roughness map, normal map, procedural textures, photoscanned assets, displacement mapping, detail map
- **Then the world:** world dressing, instancing, scatter by rule, dynamic reflections, atmospheric scattering, particle system
- **Then the lens:** per-object motion blur, depth of field, filmic tone mapping, bloom + color grading, cinematic finish
- **Use with the library:** technique gives the behaviour, library gives the exact detail, real photo gives the proof

## Surface techniques

### Material models
- **PBR:** PBR materials, physically based rendering, metalness workflow, specular workflow, energy conservation, microfacet reflection, GGX highlight, base colour map, albedo map, metalness map, specular map, layered material, uber shader, measured material
- **Coats and films:** clearcoat, clearcoat flake shader, metallic flake paint, pearlescent paint, candy paint, lacquer layer, varnish layer, orange peel paint, thin film interference, iridescence, oil film rainbow, heat tint on steel, anodised colour
- **Cloth and hair:** sheen, velvet edge glow, fuzz layer, thread normal, anisotropic highlight, brushed metal streak, hair cards, hair strand shading, fur shells

### Relief
- **Maps:** roughness map, normal map, bump map, height map, displacement mapping, vector displacement, tessellation, micro displacement, detail normal, blended normals, cavity map, curvature map, micro scratches
- **Depth in flat walls:** parallax mapping, parallax occlusion mapping, relief mapping, self-shadowed joints, silhouette clipping, interior mapping, fake room behind window

### Making texture
- **Procedural:** procedural textures, Perlin noise, simplex noise, Worley noise, Voronoi cells, fractal noise, domain warping, triplanar mapping, world-space texture, tri-planar rust, stochastic tiling, texture bombing, gradient by height, dirt mask, edge wear mask
- **From life:** photoscanned assets, photogrammetry, laser scan, scanned material, de-lit texture, trim sheet, tileable scan, decals, leak decal, tyre mark decal, poster decal
- **Cut-outs:** alpha mask, alpha-cut foliage, alpha test, alpha to coverage, dithered transparency, torn paper mask, net and lace mask

### Light inside matter
- **Scattering:** subsurface scattering, skin diffusion profile, translucency, leaf translucency, wax glow, marble depth, milk scattering, jade glow, ear red glow, thin cloth back light, paper lamp glow
- **Clear matter:** glass transmission, refraction, rough glass, frosted glass, tinted glass by thickness, absorption by distance, dispersion, internal reflection, gem fire, ice cracks inside

## Light techniques

### Sources
- **Set-up:** key light, fill light, rim light, bounce card, practical lamp, area light, softbox highlight, image-based light, HDR environment, sky light, sun disc, light temperature, inverse square falloff, light profile of a lamp
- **Glowing things:** emissive material, emissive lighting, emissive + bloom, hot steel glow, blackbody colour, neon tube, LED strip, screen glow on face, lava crust glow, bioluminescence, sea sparkle, firefly pulse, jellyfish glow, deep sea lure, glowing fungus, phosphorescent paint

### Light through air and water
- **Beams:** volumetric lights, light shaft, god rays, crepuscular rays, dust beam, headlight cone in fog, stage beam, window beam, light under a door
- **Focused light:** caustics, pool light net, glass caustic, ring caustic of a metal band, underwater sun rays, water light on a ceiling

### Light transport
- **Bounce:** global illumination, colour bleeding, light probe, irradiance volume, lightmap, radiosity, path tracing, screen-space global illumination, one-bounce fill, sky bounce, floor bounce

## Shadow techniques

### Kinds
- **Shape:** soft shadows, contact hardening shadow, penumbra by distance, percentage closer soft shadows, cascaded shadow maps, shadow map resolution, contact shadow, screen-space shadow, ray traced shadow, alpha-cut leaf shadow, coloured glass shadow, cloud shadow
- **Dark in corners:** ambient occlusion, ground-truth ambient occlusion, baked occlusion, bent normal, cavity darkening, joint darkness, under-edge darkness
- **Clean shadow:** shadow bias, stable shadow texels, shadow fade distance, no shadow acne, no peter panning

## Reflection techniques

### Kinds
- **Mirrors:** dynamic reflections, planar reflection, wet street mirror, still lake mirror, polished floor mirror, screen-space reflection, ray traced reflection, reflection probe, parallax corrected probe, cube camera
- **Behaviour:** Fresnel edge, grazing angle mirror, stretched reflection on wet road, broken reflection in ripples, blurred reflection by roughness, glints, sparkle of snow, sun path on the sea

## Water and flow techniques

### Surface
- **Waves:** animated normals, two-layer wave normals, ocean spectrum waves, Gerstner waves, moved wave mesh, capillary ripples, wind patches, wave foam mask
- **Contact:** ripple simulation, drop rings, wheel splash rings, wake, foot ripple, rain rings, height-field water, shoreline wash, wet band
- **Flow:** flow maps, flow maps + mist, two-phase flow, eddy behind stone, foam line, mist at impact, spray cloud, pipe flow, drain whirl, lava flow map
- **Depth:** depth colour, water absorption, underwater fog, refraction offset, bottom caustics

## Air and effect techniques

### Atmosphere
- **Scattering:** atmospheric scattering, Rayleigh scattering, Mie scattering, aerial perspective, height fog, sun halo in haze, horizon softening, dust haze, smog layer
- **Volumes:** volumetric fog, volumetric smoke, volumetric clouds, ray marching, Beer law darkening, powder edge, self-shadowed smoke, silver lining, god rays in fog, ground mist, steam plume, breath in cold

### Particles and heat
- **Particle system:** dust motes, rain streaks, snow, sparks, embers, ash, insects, pollen, spray drops, sand grains, instanced particles, soft particles, particle light, trail by speed
- **Heat:** heat haze distortion, air shimmer over road, jet exhaust shimmer, furnace mirage, refraction pass, pressure ring
- **Simulation:** fluid simulation, cloth simulation, rigid bodies, soft bodies, breakage, granular flow, position based dynamics, deterministic replay

## World building techniques

### Many things
- **Copies:** instancing, instanced foliage, hardware instances, variation by instance, scatter by slope, cluster and gap, level of detail, impostor card, crowd instances
- **Plants:** leaf cards, crossing cards, wind sway, branch bend, leaf flutter, grass blade field, fallen leaf scatter, moss by height, ivy growth
- **Buildings:** procedural architecture, storey and bay rules, window grid, balcony variation, rail and sill parts, roof clutter, shop sign layer, pipe and cable layer, plaster damage by rain side
- **Filled places:** world dressing, set dressing layers, near middle far layers, personal traces, tools in use, worn path, cable clutter, safety signs, rubbish in corners

### Shape by formula
- **Fields:** signed distance fields, smooth union, metaballs, liquid metal, boolean cut, rounded cut, distance field text, distance field shadow, sphere tracing
- **Mesh care:** bevel + subdivision, rounded edge, support loop, weighted normals, smooth lathe, weld bead, cast radius, part gap

## Camera and finish techniques

### Lens and shutter
- **Movement:** per-object motion blur, camera motion blur, 180 degree shutter, sub-frame average, wheel spoke blur, rotor blur, velocity buffer
- **Focus:** depth of field, bokeh shape, cat-eye bokeh, focus pull, near blur, tilt focus, macro falloff
- **Lens truth:** chromatic edge, lens breathing, vignette, flare from a source, lens dirt, barrel distortion, exposure adaptation

### Picture finish
- **Tone:** filmic tone mapping, ACES curve, highlight roll-off, open shadows, white balance, exposure lock, dither
- **Grade:** bloom + color grading, bloom above white only, shot matching, look table, skin protection, cinematic finish, fine grain, halation, print softness
- **Clean picture:** anti-aliasing, temporal jitter, specular anti-aliasing, mipmaps, anisotropic filtering, no flicker, no banding, linear workflow

## Mistakes with techniques

### Avoid
- **Showing off:** effect with no real cause, glow on things that do not glow, fog everywhere, bloom over everything, rays without a bright source, wet floor on a dry day
- **Wrong size:** giant noise, thick grass blades, huge drops, blur that makes a ship a toy
- **Half done:** emissive with no light on neighbours, wet with no reflection, smoke with no shadow, leaf without back light, window without room
