#!/usr/bin/env python3
"""Milo Animation Formula: writes the scene-locked formula to /output/entry.txt.

Kit rule: /output/entry.txt must be UTF-8 text of 1-1000 characters.
The formula below is the complete entry (dense, production-ready).
"""
import os

FORMULA = """MILO SCENE-LOCK FORMULA
CHAR LOCK (verbatim): Milo, small orange tabby, cream belly, amber eyes, pink nose, white chest patch, short fur. Rain Lantern: round paper lantern, warm amber glow, bamboo handle, soft halo.
SOUND LOCK: rain loop -18dB; lantern hum 220Hz sine -30dB; piano 72bpm D minor; voice: warm female, slow, same ID.
VISUAL LOCK: teal-blue night grade, amber key light, 24fps, 16:9, 1080p, grain 5%, dolly-in, eye level, 35mm.
TEMPLATE: [CHAR LOCK]+[SCENE]+[ACTION]+[LIGHT]+[SOUND LOCK]+"cinematic, consistent character, no text". Neg: blurry, deformed, extra legs, color drift, wrong cat.
WORKFLOW: 1 lock 3 ref stills 2 keyframes, seed locked 3 animate, motion 5 4 upscale 1080p 5 grade DaVinci 6 mix Audition 7 QC/scene: drift? regen, same seed+refs.
SCENES: S1 rainy street, Milo enters, wide; S2 alley, lantern flickers, close; S3 Milo touches lantern, glow rises; S4 rain eases, amber spreads; S5 lantern lifts, Milo follows; S6 dawn, Milo+lantern, hero shot."""

def main():
    text = FORMULA.strip()
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of 1-1000"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()
