# Textures, sprites and fonts

Import source files in **Assets → + → Import** after saving the level. A texture may supply several materials and sprites. Their settings use the same source image.

## Texture

Choose **Texture** and select a PNG or JPEG. PNG preserves transparent pixels. In the Inspector, **File** identifies the image in the level. Use **sRGB** for color artwork. Check the source’s encoding for numerical data such as masks. Two more settings affect how it looks when sampled.

| Setting | Use |
|---|---|
| Filter → Point | Keep sharp pixel boundaries in pixel art |
| Filter → Bilinear | Blend neighboring pixels for a smooth edge |
| Wrap → Repeat | Repeat the image across a tiled floor |
| Wrap → Clamp | Continue the edge colors beyond the image |
| Wrap → Mirror | Reverse every other repetition to join edges |

To test tiling, assign a texture to a material on a cube, set **Tiling X** to `2` and switch between Repeat and Clamp. If the material uses a custom shader, check which UVs the graph supplies to its texture sample.

## Sprite

1. Import a texture. Choose **Assets → + → Create → Sprite** and select the texture.
2. Leave **Rect Width** and **Rect Height** at zero to use the whole image. For a crop, enter a lower-left corner in **Rect X** and **Rect Y**, then a width and height in pixels.
3. Set **Pivot X** and **Pivot Y**. A pivot of `(0.5, 0.5)` is centered. Use `(0.5, 0)` for a sign that should turn around its base.
4. Set **Pixels Per Unit** to control the image size at unit scale. **Mesh Type** controls how closely the drawn geometry fits the sprite.
5. Choose **Create → Sprite** in the main editor and assign the new asset to the [Sprite object](sprite-text.md#sprite).

For a 512 × 256 texture containing two square icons side by side, the right icon has Rect X `256`, Rect Y `0`, Width `256` and Height `256`. At 128 pixels per unit, it fills a two-unit square.

## Font

New Text objects use **Caviar Dreams**. Import a TTF, OTF or TTC file for a different typeface. Select the font asset and choose a **Face Index** if the file contains several faces. Increase **Sampling Point Size** for closer views. Larger values consume more texture space per character.

Use **Font Size** on the Text object to control the size of the sign. Test its actual wording, including punctuation and characters from every language you use.
