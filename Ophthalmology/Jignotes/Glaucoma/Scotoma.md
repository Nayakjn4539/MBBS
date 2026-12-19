---
status: pending
tags: []
subject: Ophthalmology
topic: Scotoma
up: 121.1
Date: 2026-02-21
Time: 11:07
video link:
---

A scotoma is defined as an area of partial or complete loss of vision surrounded by a field of relatively normal vision within the visual field. It is a highly significant clinical finding that can localize lesions within the [[Retina|retina]], [[optic nerve]], or higher visual pathways.

#### Classification Based on Patient Perception

1. **Positive Scotoma:** The patient actively perceives a fixed dark or black spot in their field of vision. It typically corresponds to lesions in the retina or choroid (e.g., active choroiditis).
2. **Negative Scotoma:** The patient does not perceive a dark spot; rather, there is just a missing area of vision or a blank spot, usually corresponding to lesions of the optic nerve or higher visual pathways.

#### Classification Based on Severity

1. **Absolute Scotoma:** An area where visual perception is totally lost to all light intensities.
2. **Relative Scotoma:** An area where vision is only partially impaired; large or bright targets may be perceived, but smaller or dimmer targets are not.

---

### Specific Types of Scotomas and Their Etiologies

Different patterns of visual field loss are highly diagnostic for specific ocular or neurological pathologies.

**Table: Characteristic Scotomas and Associated Conditions**

|Name of Scotoma|Characteristic Defect|Associated Conditions|
|:--|:--|:--|
|**Central Scotoma**|Involves the central fixation point (macula), leading to severe loss of central vision.|[[Optic Neuritis]], Toxic amblyopia (e.g., tobacco, alcohol), Macular hole, Macular degeneration, tumors compressing the optic nerve.|
|**Centrocaecal Scotoma**|Extends from the blind spot to involve the central fixation area.|Toxic optic neuropathy (e.g., tobacco amblyopia), Optic nerve lesions.|
|**Paracentral Scotoma**|Small, wing-shaped defect appearing between 10° and 20° of fixation (Bjerrum's area). Earliest clinically significant visual field defect in glaucoma.|Early Primary open-angle glaucoma (POAG).|
|**Seidel's Scotoma**|Sickle-shaped or comma-shaped defect formed when a paracentral scotoma fuses with the blind spot.|Progression of [[Glaucoma]].|
|**Arcuate Scotoma / Bjerrum's Scotoma**|Arches over the macula from the blind spot and ends sharply at the horizontal raphe.|Glaucoma, Optic disc drusen, High myopia, [[Anterior Ischemic Optic Neuropathy]] (AION).|
|**Ring Scotoma / Double Arcuate Scotoma**|Formed when superior and inferior arcuate scotomas fuse together.|Advanced Glaucoma, early to mid-stage [[Retinitis Pigmentosa and Night Blindness\|Retinitis pigmentosa]].|
|**Junctional Scotoma of Traquair**|Ipsilateral central/centrocaecal scotoma combined with a contralateral superotemporal quadrant defect.|Lesions at the anterior [[optic chiasm]] (e.g., [[Pituitary adenoma]], [[Meningioma]]).|
|**Scintillating Scotoma**|Shimmering, transient blind spot often accompanied by zigzag lines (fortification spectra).|[[Migraine]] (Visual aura).|

---

### Investigations and Findings

The detection and mapping of a scotoma rely heavily on both subjective and objective visual field testing.

- **Perimetry (Visual Field Charting):**
    - **Kinetic Perimetry:** Uses a moving target (e.g., Goldmann perimeter, Bjerrum's screen) to map the boundaries of the scotoma.
    - **Static Perimetry:** Uses stationary targets of varying luminance (e.g., Humphrey field analyzer) to quantify the depth and density of the scotoma. It is the gold standard for monitoring glaucoma progression.
- **Amsler Grid Test:** Specifically evaluates the central 10 degrees of the visual field. Highly effective in detecting central scotomas and metamorphopsia (distortion of lines) associated with macular diseases like [[Age-related macular degeneration]].
- **Photostress Test:** Helps differentiate between a central scotoma caused by a macular lesion versus an optic nerve lesion. Recovery time is significantly prolonged in macular diseases, while it remains normal in optic nerve diseases.

> [!warning] Diagram alert: 
> Visual field charts demonstrating the progression of glaucomatous damage: starting from a small Paracentral Scotoma -> enlarging into a Seidel's Scotoma -> arching into an Arcuate (Bjerrum's) Scotoma -> and finally fusing to form a Ring Scotoma, leaving only a central and temporal island of vision.

---

### Clinical Implications

- **Glaucoma Progression:** The progression from a small paracentral scotoma to a Seidel's scotoma and eventually a ring scotoma is the hallmark of untreated or poorly controlled glaucoma. Because these defects initially spare the central [[macula]], patients are often asymptomatic until late in the disease.
- **Optic Chiasm Localization:** The presence of a Junctional scotoma of Traquair is highly localizing. It indicates a lesion compressing the junction of the optic nerve and the optic chiasm, where the inferonasal fibers of the contralateral eye loop forward (von Willebrand's knee) before traveling backward.

---

tags: []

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
