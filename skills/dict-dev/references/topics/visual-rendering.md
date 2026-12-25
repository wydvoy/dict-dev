# Visual rendering

**Use when** the picture itself matters: games, 3D viewers, simulation, architecture, product configurators, video, scientific images, maps.
**Dictionary:** game-development/light-transport, game-development/lighting-shadows, game-development/surfaces-nature, game-development/shaders-materials, game-development/camera-image, game-development/antialiasing-upscaling, game-development/rendering-pipeline, game-development/vfx-particles, game-development/environment-art

## Thin and built out

| | Thin version | Built-out version |
|---|---|---|
| Light | One sun, flat ambient | Light in real units, indirect light with a chosen method, night and interior cases |
| Shadow | Default shadow map | A method per distance and light type, plus contact and ambient occlusion so objects sit on the ground |
| Materials | Colour and roughness | Layers, wear where use causes it, response to rain, dust and age |
| Reflections | One probe | A fallback chain, with the switch between methods hidden |
| Air and water | Distance fog | Scattering shared by sky, haze and light, with water that absorbs by depth |
| Camera | Default tone mapping | Exposure range, tone curve, lens effects and grading chosen for a stated look |
| Motion | Judged from screenshots | Judged in movement: shimmer, ghosting, flicker, detail popping |

## Practices

- Name the target look with three to five reference photographs or films, and say what to take from each.
- Fix the order: linear light, exposure, material values, indirect light, then effects. Later steps cannot repair earlier ones.
- Choose one method per problem and write its failure case next to it. Screen-space methods lose what is off screen, probes leak, temporal methods ghost.
- Assign every pass a share of the frame budget before building it.
- Spend detail where the eye goes first: silhouette, faces, hands, contact with the ground, light edges.
- Keep readability above realism. People must find the important thing in every lighting condition.

## Same problem in other fields

- Film lighting: key, fill and rim describe intent better than lists of light sources.
- Data visualisation: visual hierarchy and colour-blind safety are the readability rules of a scene.
- Product photography: edge highlights sell a shape, so bevels and large soft lights matter more than texture.
- Level of detail: map zoom levels, where each level shows different things and not only fewer.

## Settle by prototype

The indirect light method, the tone curve and the anti-aliasing method. Render one hard scene (interior with a bright window, foliage in wind, a wet street at night) with each candidate and compare blind.

## Proof

- Paired captures from the same camera path, before and after, judged without knowing which is which.
- A match against a reference photograph under the same light and lens.
- A slow camera move and a fast camera move, recorded at the target resolution, checked for shimmer and ghosting.
- GPU time per pass on the slowest supported hardware.
