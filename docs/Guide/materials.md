# Materials

Select a material in **Assets** to edit all objects that use it. For an independent variation, select a mesh and choose **Make Unique** beside its material field first.

## Try a normal map and a fade

1. Select a material and assign an RGB **Normal Map**. Try **Normal Strength** at 0, 1 and 2. Animate it under **Material / Normal Strength**. If dents look raised, toggle **Flip Green**.
2. Use a **Lit** graph on a plane with UV0. Leave **Output → Normal (Tangent Space)** empty to use the material map. For detail, connect the **UV** node set to UV1 to **Sample Texture 2D**, then feed RGB through **Normal Unpack**. Use **Normal Blend** with the material normal and the detail normal. Connect the result to the normal output. The mesh needs UV0 for its tangent basis.
3. Set the material to **Fade**. Multiply **Material Inputs → Alpha** by **Vertex Color → Alpha** or an exposed Float. Send the product to **Output → Alpha**. **Transparent** keeps highlights as the surface fades. In **Opaque** the editor dims the Alpha label and skips work used only by Alpha.
4. In the graph preview, choose a material to follow its mode. With the default preview material you can try different modes without changing a level asset. The instruction list follows the preview.

Blended surfaces skip depth writes and shadow casting. For hard-edged holes with shadows, use **Standard → Cutout**. A binary alpha mask still follows the chosen blending mode. [Browse the shader node library](../ShaderGraph/Nodes/README.md).

## Animate a material

Enable **Limit Range** on a graph Float and set its minimum and maximum to get a slider on the default and on exposed material values. The material updates while you drag. **Reset All Properties** restores the graph defaults on this material only. One Undo restores all the overrides together. Standard material inputs and animation tracks are preserved.

Open the [Shader Graph guide](../ShaderGraph/README.md) to create a graph and assign it to an opaque material. Add an exposed Float property named **Glow**, multiply an HDR color by Glow and connect the result to **Emission**. Set a usable range such as 0 through 5.

Select the **material** in Assets. Use **Animation → Add Node → Shader Properties / Glow**, or right-click its field and choose **Animate Property**. To make a pulse, choose **Add Node → Keyframe**, add Glow with **+ Add Property** and enter `0` at 0 seconds, `4` at 0.2 seconds and `0` at 1 second. A Broadcast track named `Pulse` will restart the pulse each time a Trigger broadcasts `Pulse`.

- A graph property must be exposed, numeric and connected to a relevant output to have a visible effect. Color and HDR Color use RGB. Texture references stay fixed.
- Each material has its own inputs. Every object using the same material sees its animation. Choose **Make Unique** on an object's material field for an independent copy.
- Renaming a graph property preserves its binding. Before deleting, hiding or changing the type of an animated property, remove or retarget its dependent animations.
- Shader vertex offsets change appearance and editor picking. Collision stays on the authored mesh. Keep the maximum offset large enough to avoid clipping.

See [Shader Lab](shader-lab.md) for a material with two normal maps and glass that keeps its highlights.
