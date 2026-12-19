---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 44
---

# Tissue Preparation

### General Overview of Tissue Processing

In routine histology and histopathology, a specimen is sliced into pieces of approximately 0.5 cm and processed into 5–7 μm thin sections. These thin sections are mounted on glass slides to make them suitable for microscopic examination.

> [!warning] Diagram Alert
> flowchart showing the sequential steps of tissue processing from collection to mounting

### Major Steps in Tissue Preparation

**Mnemonic to remember the sequence:**
***C*atching *F*rogs *G*ives *P*eople *S*ome *S*erious *M*emories**
(Collection, Fixation, Grossing, Paraffin block making, Sectioning, Staining, Mounting).

**1. Tissue Collection**

- Suitable tissue is collected from cadavers, forensic autopsies, surgical procedures, or animal models.
- Collection must be done with proper permission from ethics and research committees.

**2. Tissue Fixation**

- The collected specimen is preserved to retain its biological structure without significant distortion or decomposition.
- 10% formalin is the most commonly used fixative.
- **Mechanism:** Fixatives cross-link [[proteins]] (such as [[enzymes]]) within the tissue.
- **Other fixatives:** Glutaraldehyde, mercuric chloride, and osmium tetroxide (which is highly toxic).

**3. Grossing**

- This step involves observing the tissue for gross pathological changes and selecting a suitable part for microscopic examination.
- The selected area is then cut into slices that are approximately 5 mm thick.

**4. Paraffin Block Making**

- Because cells contain 50–60% water, generating extremely thin sections (5–7 μm) is difficult. The tissue must be processed to replace the water with a firm material like paraffin wax.
- This stage involves four sub-steps:
  1. **Dehydration:** The tissue slice is treated with ascending grades of alcohols (50%, 70%, 90%, and absolute/100% alcohol) to gradually remove water from the tissue.
  2. **Clearing (Removal of alcohol):** The tissue is treated with xylene, a clearing agent. The clearing agent makes the tissue clear by altering its refractive index.
  3. **Infiltration:** The tissue is submerged in melted paraffin, which replaces the xylene by infiltrating the tissue.
  4. **Embedding (Block making):** The tissue is fixed in the melted paraffin and allowed to cool into a solid block, rendering it suitable for sectioning.

**5. Tissue Sectioning**

- A microtome is the instrument used to create thin sections of the tissue.
- The paraffin block is secured to the microtome, and a knife or blade cuts it into 5–7 μm thin sections.
- These sections are carefully transferred to glass slides.

**6. Staining**

- A section on a glass slide is stained with suitable dyes for the visualization of specific structures.
- Hematoxylin and eosin (H&E) are the most commonly utilized stains.

**7. Mounting**

- The stained section is mounted using a coverslip and DPX (a transparent glue).
- This final step preserves the slide and prepares it for observation under a microscope.

### Routine Staining: Hematoxylin and Eosin (H&E)

- **Hematoxylin:** A basic dye obtained from the wood of the _Hematoxylon campechianum_ tree. It heavily stains acidic structures, including nuclei, calcium deposits, fibrin, muscle cross striations, and the matrix in cartilages.
- **Eosin:** An acidic dye derived from fluorescein. It stains basic or eosinophilic compounds, such as [[cytoplasm]], collagen fibers, muscle fibers, and red blood cells.

**Table: Sequence of H&E Staining**

| Step | Action               | Method/Agent                                                                    |
| :--- | :------------------- | :------------------------------------------------------------------------------ |
| 1    | Deparaffinize        | Treat the section with xylene to remove wax.                                |
| 2    | Rehydrate            | Treat with descending grades of alcohol (100% down to water).               |
| 3    | Primary Stain        | Apply hematoxylin.                                                          |
| 4    | Differentiate / Wash | Remove excess hematoxylin using acid-alcohol followed by a water wash/bath. |
| 5    | Counterstain         | Apply eosin.                                                                |
| 6    | Dehydrate            | Pass the slide through ascending grades of alcohol.                         |
| 7    | Mount                | Secure a coverslip using DPX.                                           |

### Special Preparation Technique: Decalcification

Calcified tissues, such as bones, cannot be sectioned properly using a routine microtome.

- Decalcification is a technique utilized to remove deposited minerals from the tissue matrix to facilitate proper sectioning.
- **Agents used for Decalcification:**
  - Strong mineral acids: Nitric acid and hydrochloric acid.
  - Weak organic acids: Formic acids.
  - Calcium chelating agents: EDTA.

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
