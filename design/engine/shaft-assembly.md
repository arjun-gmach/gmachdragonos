# Shaft assembly: fits, tolerances and GD&T

Compressor/turbine shaft for the Dragon 100 rotating group.

## Fits

| Feature | Fit | Note |
|---|---|---|
| Compressor and turbine wheel seats | **H8/k7** | Relaxed from H7/k6 for manufacturability |
| Bearing seats (shaft and housing) | Per bearing manufacturer | Follow the bearing catalogue for the chosen bearings |

## Datums and geometric tolerances

- **Datum axis A–B** is the common axis of the two bearing journals.
- **Do not put runout on the datum features themselves** relative to A–B. That callout references the axis built from the same features and controls nothing. Control the form of the datum journals with cylindricity or circularity instead.
- Runout of the wheel seats, shoulders and other functional diameters is called out relative to A–B.

## General tolerances

ISO 2768 general tolerance note on the drawing.

## Drawing review findings

A review of the shaft drawing found ten issues across functional errors, missing information and completeness. The most critical:

1. Self-referencing runout callout on the datum journals (see above)
2. Missing size tolerances on functional diameters
3. No general tolerance note (ISO 2768)
4. No balance specification for the rotating assembly

The ten issues are open.

## Manufacture

The turbine spindle is machined in-house in stainless steel. CAM is programmed in Fusion 360 for 4-axis milling on the router with a rotary axis (see [`manufacturing.md`](manufacturing.md)).
