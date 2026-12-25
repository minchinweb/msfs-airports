"""Generate the runway's ground material: dark mown grass that the sim should keep clear of snow.
Needs numpy and Pillow:  python airport-cee6/tools/gen_turf.py

Why not the stock grass: the default CEE6 runway is already stock grass, and in winter the sim covers it with snow and braking
is poor.  The SDK has no switch for snow on the ground (NoSnow is for placed models only).  Its projected-mesh page says what
decides the cover: darker ground gets less snow, and asphalt, cement and paint materials get less still.  So this material
looks like grass, is dark, and is typed SURFACE below.  The Runway element's own `surface` stays the stock grass material.
To try a true grass type instead, set SURFACE = "GRASS" (or "HARD_TURF"), re-run, and rebuild.
"""

from pathlib import Path

from PIL import Image
import numpy as np

SURFACE = "ASPHALT"
GUID = "{C1BE30F1-60C0-4E1B-9C1D-7B7A4F0CEE61}"
OUT = Path(__file__).resolve().parents[1] / "PackageSources/materials"
N = 1024


def noise(rng, cx, cy):
    """Smooth tiling noise, 0 to 1, with roughly cx by cy features across the tile."""
    fx, fy = np.meshgrid(np.fft.fftfreq(N) * N / cx, np.fft.fftfreq(N) * N / cy)
    f = np.fft.fft2(rng.standard_normal((N, N))) * np.exp(-(fx**2 + fy**2))
    a = np.real(np.fft.ifft2(f))
    return (a - a.min()) / (a.max() - a.min())


def main():
    (OUT / "Textures").mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(6)
    blades = 0.6 * noise(rng, 260, 420) + 0.4 * rng.random((N, N))
    patch = noise(rng, 5, 5)
    dry = np.clip(noise(rng, 40, 40) * 2.2 - 1.2, 0, 1)
    v = 0.62 + 0.5 * blades + 0.22 * (patch - 0.5)
    green, straw = np.array([52, 68, 32]), np.array([92, 86, 50])
    rgb = green + (straw - green) * (0.55 * dry[..., None])
    rgb = np.clip(rgb * v[..., None], 0, 255)
    img = np.dstack([rgb, np.full((N, N), 255)]).astype(np.uint8)
    Image.fromarray(img).save(OUT / "Textures/cee6_turf_albedo.png")
    # composite: metal in red, normal x in green, roughness in blue (dark = rough), normal z in alpha
    gx = (np.roll(blades, -1, 1) - np.roll(blades, 1, 1)) * 160
    gy = (np.roll(blades, -1, 0) - np.roll(blades, 1, 0)) * 160
    comp = np.dstack([np.zeros((N, N)), 128 + gx, np.full((N, N), 20.0), 128 + gy])
    Image.fromarray(np.clip(comp, 0, 255).astype(np.uint8)).save(
        OUT / "Textures/cee6_turf_comp.png"
    )
    flags = {
        "albedo": "_DEFAULT=+PRECOMPUTEDINVAVG+QUALITYHIGH",
        "comp": "_DEFAULT=+QUALITYHIGH",
    }
    for k, f in flags.items():
        (OUT / f"Textures/cee6_turf_{k}.png.FLAGS").write_text(f)
    zero = '\t\t\t<Parameter X="0.000000" Y="0.000000" Z="0.000000" W="0.000000"/>\n'
    (OUT / "cee6_turf.material").write_text(
        f'<Material Version="1.3.0" Name="cee6_turf" Guid="{GUID}" SurfaceType="{SURFACE}" Type="CODE_DIFFUSE" '
        'Metal="0.000000" Rough="0.000000" Opacity="1.000000" BlendMode="Transparent">\n'
        "\t<TagList/>\n\t<FlagList/>\n\t<TextureList>\n"
        '\t\t<Texture FileName="cee6_turf_albedo.png" Binding="MTL_BITMAP_DECAL0"/>\n'
        '\t\t<Texture FileName="cee6_turf_comp.png" Binding="MTL_BITMAP_NORMAL_ROUGH_METAL"/>\n'
        "\t</TextureList>\n\t<Attributes>\n"
        '\t\t<Diffuse Red="1.000000" Green="1.000000" Blue="1.000000"/>\n'
        '\t\t<Emissive Red="0.000000" Green="0.000000" Blue="0.000000"/>\n'
        '\t\t<UVOffset U="0.000000" V="0.000000"/>\n\t\t<UVScale U="1.000000" V="1.000000"/>\n'
        "\t\t<UVRotate>0.000000</UVRotate>\n\t\t<ExtraParameters>\n"
        '\t\t\t<Parameter X="0.020000" Y="0.600000" Z="0.000000" W="1.000000"/>\n'
        f"{zero}{zero}\t\t</ExtraParameters>\n\t</Attributes>\n</Material>\n"
    )
    print("cee6_turf", SURFACE, GUID)


if __name__ == "__main__":
    main()
