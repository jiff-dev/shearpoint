# Credits and licences

## Earth
- **Satellite colour**: ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium. CC BY 4.0. Changes made: resampled, packed, sharpened with invented detail close to the ground.
- **Heights**: Terrain Tiles (Mapzen, hosted on AWS), which combines SRTM, GMTED2010, ETOPO1, EU-DEM and national data. © the data providers listed at github.com/tilezen/joerd/blob/master/docs/attribution.md. Changes made: ground levelled along runways, sea level enforced at coasts.
- **Heights of steep land** (fetched while flying): Copernicus DEM GLO-30. © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018, provided under COPERNICUS by the European Union and ESA; all rights reserved. Changes made: resampled and mixed with the heights above.
- **Airports and runways**: OurAirports, public domain.
- **Mykonos buildings, roads, walls, pools and beaches** (`earth/sites`): © OpenStreetMap contributors and Overture Maps Foundation, release 2026-12-16.0. ODbL 1.0. The derived data in that folder is under the same licence. Wall colours, windows, doors and many building heights are invented.

- **Buildings, roads and airport surfaces of the rest of the world** (fetched while flying): © OpenStreetMap contributors, Microsoft, Google, Esri Community Maps contributors and others, through the Overture Maps Foundation. ODbL 1.0. Most heights outside North America, all facades and most colours are estimated or invented.
- **Parks, pitches, beaches, woods, single trees, hedges, power lines, wind turbines and masts** (fetched while flying): © OpenStreetMap contributors, through the Overture Maps Foundation. ODbL 1.0. Heights of pylons follow from their voltage, sizes and kinds of trees are invented.
- **Real weather** (fetched on request): Global Forecast System of the National Weather Service, NOAA, United States. Public domain. NOAA does not endorse this game. The numbers are turned into wind, cloud, rain, snow and haze by the game.

The Earth is for play. It is not for navigation.

## Queenstown map
- **Aerial photographs** (0.15 m, 2025-2026, Otago): Sourced from the LINZ Data Service, imagery by Landpro for the Otago Regional Council and partners. Licensed CC BY 4.0. Changes made: resampled, rotated to the runway, colour-graded, block-compressed.
- **Laser-scan heights** (Queenstown 2016 and 2021 DEM and DSM): Toitū Te Whenua Land Information New Zealand and Queenstown Lakes District Council. CC BY 4.0. Changes made: resampled, river and lake beds carved, trees and buildings derived.
- **Wider terrain**: Terrain Tiles (Mapzen, hosted on AWS), which combines LINZ, SRTM, GMTED2010 and ETOPO1 data. © the data providers listed at github.com/tilezen/joerd/blob/master/docs/attribution.md
- **Distant satellite picture**: contains modified Copernicus Sentinel data.
- **Buildings, roads, water and airport outlines**: © OpenStreetMap contributors and Overture Maps Foundation, release 2026-12-16.0. Open Database Licence (ODbL) 1.0. `game/nz/objects.z`, `pave.z`, `river.z` and `taxi.json` are a derived database and are offered under the same licence.

The map is for play. It is not for navigation, and buildings carry invented wall colours and interiors.

## Light aircraft
Outer shell, cabin, wheels, propeller and textures are adapted from the **FlightGear C172P** by onox, ludomotico, Gilberto Agostinho, Fernando Barbosa, Wayne Bragg, Daniel Dubreuil, Jonathan Redpath, Tuomas Kuosmanen, Anders Gidenstam, Jonathan Schellhase, D-ECHO and others (full list in `c172p/README.md` and `c172p/Thanks`).
Licensed **GNU GPL version 2** (`c172p/LICENSE`). Changes made in December 2026: converted to a mesh carried by the game's structure, some small parts left out, recoloured, maker's marks and registration replaced. The original files are in `third_party/c172p` of the source package, the converter is `tools/aircraft/pack_c172.py`.

The files in `game/aircraft` are therefore under the GPL. Anyone who passes the game on must pass on this notice and the source as well.

## Parked and driving vehicles
Modelled by code for this project (`tools/props`). They are not copies of real models and carry no maker's marks. Their positions were found in the aerial photographs credited above, and the photographs were retouched to remove the printed vehicles. The letters on the number plates are drawn with DejaVu Sans Bold (Bitstream Vera licence, free to use and embed); the plate numbers are random.

## Engine and textures
Godot Engine, MIT licence. Ground, bark and leaf textures from the earlier versions are listed in the README.

## Airline paint
- **Airlines**: the names, colours and marks of real airlines belong to those airlines. They are shown the way aircraft look in the real world; no airline has anything to do with this game or supports it. The tails and letterings are simple drawings made by code for this project and only resemble the real ones, the names are set in free fonts. If an airline objects, its paint is taken out: delete `packs/Airlines.pck` and the invented airlines come back.
- **Boeing, Airbus** and the names of their aircraft are trademarks of their owners, who have nothing to do with this game.
- Lettering: Inter, Archivo, Montserrat, Cinzel, Playfair Display, Nunito and Poppins (SIL Open Font License), GNU FreeSerif and DejaVu Sans. Only pictures of the words are in the game, not the fonts.

Ground up close: "Leafy Grass", "Forrest Ground 01", "Leaves Forest Ground", "Dense Sand", "Marble Cliff 03", "Rock Face 03" and "Rocky Trail" from Poly Haven (polyhaven.com), CC0, changed in colour and contrast. Ground photographs: "Rocky Terrain 03" and "Aerial Grass Rock" from Poly Haven (polyhaven.com), CC0, changed in colour and contrast. Concrete and asphalt of the airports: "Asphalt 04" and "Aerial Asphalt 01" from Poly Haven, CC0, evened out and changed in colour. Surfaces of vehicles, decks and walls: "Green Metal Rust", "Metal Plate" and "White Plaster 02" from Poly Haven, CC0, reduced to their detail.

## Voices
- **Tower, pilots, co-pilot, ground and cabin crew, warnings**: spoken by the free voices of Kokoro-82M (hexgrad, Apache License 2.0, run with kokoro-onnx, MIT License) and made to sound like a radio by `tools/voice/bake.py`. The model itself is not in the game, only what it said. No real person speaks.
- **Terminal of Helsinki**: outline (c) OpenStreetMap contributors (ODbL), built in Blender by `tools/blender/terminal.py`.

## Recorded sounds
Engines, cabins, weather, tyres, crashes and radio calls are real recordings from Freesound: every author, licence and link is in `licenses/SOUNDS.md`.

## Trailer
- **Music**: "t4k3 d0p3" by DJ HU15051, from the Free Music Archive, Creative Commons Attribution 4.0 (CC BY 4.0), shortened, faded and changed in loudness. The pictures are from the game itself; map data as named above and in the film.

## People
- **Passengers and ground staff**: Microsoft Rocketbox Avatar Library, Copyright (c) 2020 Microsoft, MIT License: Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions: The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software. THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE. Changes made: pictures made smaller and joined, movements stored as tables.
- **Boulders**: "Namaqualand Boulder 03", "Namaqualand Boulder 04" and "Boulder 01" from Poly Haven (polyhaven.com), CC0, laid out anew (tools/textures/boulders.py).
