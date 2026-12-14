# Page mascots

One mascot scene per page, generated in code from the brand cat renders in `bases/`
(waving cat, painter cat, envelope cat, laptop cat, headset cat) plus props drawn with cairo.

    cd tools/mascots && pip install cairocffi numpy pillow
    python3 scenes.py              # all scenes -> out/
    python3 scenes.py m-seo m-va   # just some

Copy `out/m-*.webp` to `src/assets/`, then map the page to the file name:
services in `src/build.py` (CAT_BY_SLUG), hire pages in `src/build2.py` (HMASCOT),
hub pages in the `mascot('m-...')` calls in `src/build2.py`.
SMS (`m-sms`) was made first with `scene_sms.py`-style code; regenerate others via `scenes.py`.
