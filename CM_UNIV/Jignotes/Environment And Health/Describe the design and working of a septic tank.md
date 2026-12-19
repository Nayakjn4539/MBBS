---
status: pending
tags: []
subject: Community medicine
topic: Environment And Health
up: 469
---

# Describe the design and working of a septic tank

### Design and Working of a Septic Tank

A **septic tank** is a water-tight masonry tank into which household sewage is admitted for treatment. It provides an ideal and sanitary method of disposing of human excreta and liquid wastes for individual dwellings, small groups of houses, or institutions that have adequate water supply but lack access to a public sewerage system.

> [!warning] Diagram Alert
> Cross-sectional diagram of a septic tank highlighting the inlet and outlet pipes, top manhole cover, minimum air space, upper scum layer, middle liquid layer, and lower sludge layer settled on a sloping bottom.

#### <u>Design Features</u>

*Mnemonic to remember the key design parameters:* 
**<u>C</u>razy <u>L</u>ittle <u>D</u>ogs <u>L</u>ove <u>A</u>ir <u>B</u>alloons <u>I</u>n <u>C</u>ars <u>R</u>egularly**

*   **<u>C</u>apacity:** Minimum volume should be **500 gallons** (or 20–30 gallons/2.5–5 cubic feet per person). 
*   **<u>L</u>ength:** Usually designed to be **twice the breadth**.
*   **<u>D</u>epth:** Ranges from **1.5 to 2 meters** (5–7 feet).
*   **<u>L</u>iquid Depth:** Recommended to be maintained at **1.2 meters** (4 feet).
*   **<u>A</u>ir Space:** A minimum air space of **30 cm (12 inches)** must be left between the liquid level and the undersurface of the cover.
*   **<u>B</u>ottom:** The floor slopes down towards the inlet end, which facilitates the retention of settled solids.
*   **<u>I</u>nlet and Outlet:** Both pipes must be submerged to prevent disturbance to the floating scum layer.
*   **<u>C</u>over:** The tank is sealed with a concrete slab of suitable thickness equipped with a manhole for access and cleaning.
*   **<u>R</u>etention Period:** Ideally designed for **24 hours**. *Note: Too long a retention period leads to undue septicity, whereas too short a period gives insufficient treatment*.

#### <u>Working Mechanism</u>

The purification of sewage inside and outside the septic tank occurs in two distinct stages:

**1. Stage 1: Anaerobic Digestion (Inside the tank)**
*   **Sedimentation:** Heavy solids settle to the bottom to form **"Sludge"**, while lighter solids, grease, and fat float to the surface to form **"Scum"**.
*   **Bacterial Action:** Anaerobic bacteria and fungi actively attack the organic matter, breaking the solids down into simpler chemical compounds, liquids, and gases (such as methane, $CO_2$, and ammonia) which rise as bubbles.
*   **Volume Reduction:** This digestion drastically reduces the volume of the sludge and renders it stable and inoffensive. 
*   **Effluent Release:** The partially treated liquid passing out of the outlet pipe is called the *effluent*. It is highly dangerous as it still contains numerous bacteria, cysts, helminthic ova, and suspended organic matter.

**2. Stage 2: Aerobic Oxidation (Outside the tank)**
*   **Sub-soil Irrigation:** The effluent is led into the surrounding soil via perforated or open-jointed pipes laid in trenches about 90 cm deep. 
*   **Oxidation:** Millions of aerobic bacteria present in the upper layers of the soil attack the remaining dissolved organic matter in the effluent.
*   **Stabilization:** The organic matter is oxidized into perfectly harmless and stable end-products like nitrates, $CO_2$, and water, completing the purification process.

#### <u>Operation and Maintenance</u>

*   **Avoid certain chemicals:** Routine use of soap water and chemical disinfectants (like phenol) must be completely avoided as they kill the crucial anaerobic bacterial flora inside the tank.
*   **Desludging:** Undue accumulation of sludge decreases tank capacity. The contents should be bailed out (desludged) at least once a year, or when the scum is about 7.5 cm thick, or when the combined scum and sludge thickness reaches 50 cm. The removed sludge is safely disposed of by trenching.
*   **Seeding new tanks:** Newly constructed septic tanks must be filled with water up to the outlet level and then "seeded" with ripe sludge drawn from an actively working septic tank to kickstart the decomposition process.

#### <u>Clinical Relevance & Public Health Importance</u>
*   **Sanitation Barrier:** A well-functioning septic tank acts as a critical *sanitation barrier*, breaking the chain of transmission for fecal-oral diseases like typhoid, cholera, and dysentery.
*   **Survival of Parasites:** It is clinically vital to know that while anaerobic digestion kills most pathogenic bacteria, **amoebic cysts and ova of roundworms can survive inside a septic tank**. Therefore, human contact with the raw effluent must be avoided, and proper sub-soil aerobic oxidation is mandatory before the waste is considered medically safe.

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
