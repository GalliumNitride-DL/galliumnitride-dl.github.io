# Textures, sprites and fonts

A texture is an image. If we want to put that image on a wall, we can assign it to a [material](materials.md). If we want to display the image on its own, we can make a Sprite from it. Several Sprites can even use different parts of the same image.

Select an asset in **Assets** to edit the fields below. **Name** identifies the asset in the editor. The names of the files you imported appear in separate fields.

## Texture

Use **Assets → + → Import → Texture** for a PNG or JPEG file. Choose PNG if you need transparent pixels.

| Field | Function |
|---|---|
| File | The image's path inside the level. Editing this field changes where the editor looks for the image. It doesn't copy or rename a file. To bring in a new image, use **Import**. |
| Wrap | How to read the image when the requested coordinates go beyond its edges. This becomes particularly noticeable when you increase a material's **Tiling**. |
| Filter | How the renderer chooses a color when a point on the surface falls between pixels in the image. |
| sRGB | Marks the image as color artwork. Generally leave this on for a photo or illustration. Turn it off for data stored as channel values, such as a mask that you read in a shader. This setting applies to all uses of the texture. |

### Wrap

| Option | Outside the image |
|---|---|
| Repeat | Starts again from the opposite edge. Use a seamless image for a repeating pattern. |
| Clamp | Continues the color of the nearest edge pixel. |
| Mirror | Flips every other repetition so adjacent copies meet at the same edge. |

### Filter

| Option | Appearance |
|---|---|
| Point | Picks the nearest pixel. Enlarged pixel art keeps its sharp edges. |
| Bilinear | Blends neighboring pixels for a smoother result. |
| Trilinear | Also blends between resolutions when smaller copies of the image (mipmaps) are available. The editor currently loads imported textures without mipmaps, so expect the same result as Bilinear here. |

## Sprite

**Assets → + → Create → Sprite** creates the asset. **Create → Sprite** in the main menu places a [Sprite object](sprite-text.md#sprite) in the scene. The asset defines which part of the image to draw and how large it is before you scale the object.

| Field | Function |
|---|---|
| Texture | The source image. Select a texture already in Assets. |
| Pixels Per Unit | Number of image pixels that span one level unit at object scale 1. The default is 100. Increasing this value makes the Sprite smaller. Use a positive value. |
| Pivot X | Horizontal position of the object's origin within the selected rectangle. 0 is the left edge, 1 the right edge. |
| Pivot Y | Vertical position of the origin. 0 is the bottom, 1 the top. The default pivot `(0.5, 0.5)` is the center. Rotation and scaling occur around this point. |
| Mesh Type | **Full Rect** draws the entire rectangle. **Tight** tries to follow the outline of the visible pixels to avoid drawing large transparent areas. The editor can fall back to a rectangle if the pixels are unavailable. |
| Rect X | Distance in pixels from the texture's left edge to the left of the crop. |
| Rect Y | Distance in pixels from the texture's **bottom** edge to the bottom of the crop. |
| Rect Width | Width of the crop in pixels. Zero uses the full image width. |
| Rect Height | Height of the crop in pixels. Zero uses the full image height. |

The editor limits the rectangle to the image and shifts its starting point inward if necessary. Leave all four **Rect** fields at zero to use the whole image.

For example, suppose your texture contains two square icons side by side and measures 512 × 256 pixels. To select the right icon, set **Rect X** to 256, **Rect Y** to 0 and both dimensions to 256. At 128 pixels per unit, each side of the icon measures two level units.

## Font

New Text objects use **Caviar Dreams**, the built-in font. Its settings are fixed. For your own typeface, use **Assets → + → Import → Font** and select a TTF, OTF or TTC file.

| Field | Function |
|---|---|
| Path | Where the editor looks for the font file inside the level. Changing the path leaves the file itself in place. |
| Face Index | Which face to use in a file containing several typefaces, such as a TTC collection. The first face is 0. Leave it at 0 for a single-face file. |
| Sampling Point Size | Size used to generate the character images. The default is 48. Higher values can make enlarged characters sharper, but each character uses more texture space. |

To change the size of lettering in the scene, adjust **Font Size** on the [Text object](sprite-text.md#text). If some characters are missing, check that the selected face actually contains them.
