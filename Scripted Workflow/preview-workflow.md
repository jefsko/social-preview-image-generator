# Scripted Workflow: Web Page Preview Image Generation (v0.1.0)

## Overview

This workflow programmatically generates a standardized social preview
image from a given screenshot.

## Input

-   Source image (PNG or JPG)
-   Desired output filename

## Output

-   1200 × 630 PNG image
-   Centered screenshot with soft shadow on light gray background

------------------------------------------------------------------------

## Step-by-Step Workflow

1.  Load the source image.

2.  Create a canvas:

    -   Dimensions: 1200 × 630 px
    -   Background color: #f5f7fa

3.  Calculate vertical margins:

    -   5% of height (630 × 0.05 = 31.5 → 31 px)
    -   Available height = 630 - (2 × 31)

4.  Scale image:

    -   Maintain aspect ratio
    -   Fit within available height
    -   Do not crop or distort

5.  Center image:

    -   Horizontally centered
    -   Vertically centered

6.  Apply shadow:

    -   Offset: \~8px right, \~10px down
    -   Blur radius: \~30--35px
    -   Opacity: low (subtle)
    -   Shadow must:
        -   Fade smoothly
        -   Dissipate naturally
        -   Avoid hard edges or rectangular appearance

7.  Composite layers:

    -   Draw shadow first
    -   Place image on top

8.  Export:

    -   Format: PNG
    -   Optimize for size without visible quality loss

------------------------------------------------------------------------

## Constraints

-   Do NOT crop the image
-   Do NOT modify image content
-   Do NOT add text or overlays
-   Maintain consistent visual style across all outputs

------------------------------------------------------------------------

## Command Example (Conceptual)

generate-preview\
--input screenshot.png\
--output preview.png

------------------------------------------------------------------------

## Notes

-   This workflow is deterministic
-   Same input produces identical output
-   Designed for production use after visual style is finalized
