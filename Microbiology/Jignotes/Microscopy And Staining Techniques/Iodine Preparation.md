---
status: pending
tags: []
subject: Microbiology
topic: Microscopy And Staining Techniques
up: 27
---

# Iodine Preparation

#### Components of Stain
There are three main types of iodine stains used in [[Carcinoma of Oral Cavity and Tongue#Microscopy|microscopy]] for clinical specimens. Each formulation consists of potassium iodide (KI), iodine crystals, and distilled water in varying concentrations:
*   **Lugol's iodine**: Potassium iodide (10 g) + iodine crystals (5 g) + distilled water (100 mL).
*   **D'Antoni's iodine**: Potassium iodide (1 g) + iodine crystals (1.5 g) + distilled water (100 mL).
*   **Dobell's iodine**: Potassium iodide (2.0 g) + iodine crystals (1.0 g) + distilled water (50 mL).

#### Procedure for Iodine Wet Mount
1.  Place a drop of Lugol's iodine (or alternative iodine solution) on one corner of a clean glass slide.
2.  Take a small amount of the specimen (e.g., feces) using an applicator stick and mix it thoroughly with the iodine drop to form a uniform, smooth suspension.
3.  Gently place a cover slip over the suspension, avoiding the formation of air bubbles.
4.  Examine the slide under a light microscope, initially using the low-power objective (10X) to scan, followed by the high-power objective (40X) for detailed morphological observation.

> [!warning] Diagram Alert
> Flowchart illustrating the step-by-step procedure of preparing a fecal iodine wet mount on a glass slide

#### Mechanism of Stain Action
*   **Binding to Polysaccharides:** Iodine chemically interacts with [[glycogen]] and [[starch]] to produce a distinct color change. For instance, starch cells in stool stain blue-black, while a glycogen matrix stains deep brown.
*   **Contrast Enhancement:** It penetrates the cell walls and membranes of parasites, providing strong contrast to internal structures (such as nuclei) making them stand out against the background cytoplasm.
*   **Lethal Effect:** Iodine acts as a fixative and toxic halogen to microorganisms; it rapidly penetrates, immobilizes, and kills living cells like protozoan trophozoites and helminthic larvae.

#### Observations in Iodine Mount
| Feature | Observation |
| :--- | :--- |
| **Nuclear details** | Enhanced visibility of internal structures (chromatin, karyosomes) in cysts, helminthic eggs, and larvae. |
| **Starch cells** | Stains blue-black, helping differentiate normal dietary constituents from parasitic forms. |
| **Glycogen vacuoles** | Stains deep brown (e.g., commonly seen in immature cysts of *[[Entamoeba histolytica]]* or *Iodamoeba butschlii*). |
| **Motility** | Absent. The stain immobilizes and kills the parasites, thus the motility of trophozoites and larvae cannot be appreciated. |
| **Bile Staining** | The natural bile staining property of eggs cannot be appreciated due to the overriding yellowish-brown iodine color. |

#### Uses
*   **Identification of Intestinal Parasites:**
    *   Highly effective for detailed morphological observation and species identification of protozoan cysts (e.g., *[[Giardia lamblia]]*, *Entamoeba histolytica*, *Entamoeba coli*) and helminthic eggs.
*   **Diagnosis of [[Chlamydial Infections]]:**
    *   Used to detect the [[Pathogenesis of Viral Infections#Inclusion Bodies|inclusion bodies]] of *[[Chlamydia trachomatis]]*. These intracellular inclusions contain a glycogen matrix that actively takes up the iodine stain.
    *   *Diagnostic differentiation:* Helps differentiate *Chlamydia trachomatis* from *Chlamydophila psittaci* and *Chlamydophila pneumoniae*, as the inclusion bodies of the latter two lack glycogen and do not stain with iodine.

*Mnemonic to remember the properties of Iodine Mount:* **I-O-D-I-N-E**
*   **I**nternal details enhanced (nuclei)
*   **O**bserve cysts and ova well
*   **D**ead parasites (immobilizes trophozoites)
*   **I**nclusion bodies of *Chlamydia trachomatis* stain positive (glycogen)
*   **N**o motility seen
*   **E**valuating starch (stains blue-black)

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
