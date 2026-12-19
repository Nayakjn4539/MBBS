---
status: pending
tags: []
subject: Microbiology
topic: Microscopy And Staining Techniques
up: 29
---

# Hanging Drop Preparation

**Definition and Purpose**
The hanging drop preparation is a specialized type of unstained wet preparation used in microbiology to observe the morphological characteristics and active movement of living bacteria and other microorganisms. Because the organisms are not subjected to the heat-fixation or chemical fixation required for stained preparations (like the Gram stain), they remain viable and their natural behavior can be directly observed.

**Primary Indications**
1.  **Demonstration of Motility:** The definitive test to confirm true bacterial motility (distinguishing it from random Brownian movement).
2.  **Observation of Cellular Arrangements:** Helps in viewing the natural shape, size, and arrangement of microorganisms in 3D space.
3.  **Visualization of Delicate Microbes:** Ideal for identifying thin, delicate organisms like spirochetes that are easily distorted by drying or fixing.

> [!warning] Diagram Alert
> step by step procedure of hanging drop preparation showing the depression slide, coverslip, and suspended liquid drop of the bacterial culture

### Principle and Procedure
The technique relies on suspending a droplet of liquid bacterial culture from a coverslip over a specialized glass slide with a concave depression. 

**Steps for Preparation:**
1.  Apply a thin ring of petroleum jelly or clay around the rim of the concavity on a depression slide.
2.  Place a single drop of the liquid bacterial culture or clinical specimen (e.g., watery stool) in the center of a clean coverslip.
3.  Invert the depression slide over the coverslip so the drop is centered within the concavity, pressing gently so the petroleum jelly creates a seal.
4.  Quickly flip the entire assembly over. The drop of culture now "hangs" freely from the coverslip into the air space of the depression.
5.  Examine initially under the low-power objective of a light microscope, reducing the illumination (lowered condenser and closed iris diaphragm) to increase contrast, then switch to the high-power objective. *Alternatively, a [[phase contrast microscope]] or [[dark field microscope]] can be used for superior contrast without staining.*

### Clinical Significance and Characteristic Motilities
Observing the specific pattern of motility is highly diagnostic for several pathogenic bacteria.

*   **[[Vibrio cholerae]]:** Exhibits a highly characteristic **darting motility** (often described as shooting stars) in liquid specimens such as stool or alkaline peptone water. 
    *   *Diagnostic Confirmation:* This motility can be specifically halted by adding homologous H-antisera (a process known as motility inhibition).
*   **[[Listeria monocytogenes]]:** Demonstrates a classic **tumbling motility** when cultured at room temperature (25°C), but is characteristically non-motile at human body temperature (37°C).
*   **[[Gram Negative Bacilli infections#Proteus species|Proteus species]] (e.g., *P. mirabilis*, *P. vulgaris*):** Display highly active motility in a hanging drop, which correlates with their robust swarming motility on solid agar like blood agar.
*   **[[Campylobacter jejuni]]:** Shows a rapid, darting, or corkscrew-like motility.
*   **[[Treponema pallidum]]:** This causative agent of [[syphilis]] is too thin for normal bright-field microscopy but its classic **corkscrew motility** can be observed when a hanging drop is viewed under a dark field microscope.

### Mnemonic for Highly Motile Pathogens
To remember the key motile organisms commonly tested via hanging drop, use the mnemonic:
**"Very Lively Pathogens Can Swim"**
*   **V** - Vibrio cholerae (*Darting motility*)
*   **L** - Listeria monocytogenes (*Tumbling motility at 25°C*)
*   **P** - Proteus species (*Active motility / Swarming on agar*)
*   **C** - Campylobacter jejuni (*Darting/corkscrew motility*)
*   **S** - Spirochetes (*Corkscrew motility*)

### Hanging Drop vs. Standard Wet Mount

| Feature | Hanging Drop Preparation | Standard Wet Mount |
| :--- | :--- | :--- |
| **Slide Type** | Specialized depression slide | Standard flat glass slide |
| **Specimen Drying** | Extremely slow (sealed with petroleum jelly) | Fast (exposed to air at edges) |
| **Observation Time** | Prolonged viewing possible | Short (dries out quickly) |
| **Space for Movement** | Deep 3D space allowing natural movement | Restricted 2D space (compressed by coverslip) |
| **Risk of Crushing** | No risk of crushing the microorganisms | Heavy coverslip can crush larger organisms |
| **Primary Use** | Extended observation of bacterial motility | Quick screening for parasitic cysts or ova |

### Pitfalls and Precautions
*   **Brownian movement vs. True Motility:** It is critical to differentiate true directed motility (directional movement of bacteria moving independently of one another) from Brownian movement (vibrational, non-directional jiggling caused by water molecules colliding with the cells).
*   **Fluid Currents:** Movement of the entire fluid droplet can sweep all cells in one direction. This is a physical artifact and *not* true motility. 
*   **Illumination:** Unstained bacteria are nearly transparent. The microscope's light must be significantly reduced to create enough contrast to see the cells.

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
