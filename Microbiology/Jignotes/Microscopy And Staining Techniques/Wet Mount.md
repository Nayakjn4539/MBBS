---
status: pending
tags: []
subject: Microbiology
topic: Microscopy And Staining Techniques
up: 28
---

# Wet Mount

### Overview of Wet Mount Preparation

A `Wet Mount (or unstained preparation) is a fundamental microscopic technique used in the clinical laboratory to observe living microorganisms, their motility, and their natural morphological features without the artifacts that fixing and staining might introduce.

> [!warning] Diagram Alert
> Illustration comparing the microscopic view of a Saline Mount showing motile trophozoites and an Iodine Mount highlighting the nuclear details and glycogen mass of protozoan cysts

### Types of Wet Mounts in Parasitology

Fecal specimens are routinely examined using two primary types of wet mounts, each serving a distinct diagnostic purpose:

**1. Saline Mount**
Prepared by mixing a small amount of the specimen (e.g., feces) with a drop of 0.85% physiological saline.

- **Advantages:**
  - Useful for detecting Protozoan Cysts, `Trophozoites, [[Helminthic Eggs]], and `Larvae.
  - Preserves the viability of the organisms, allowing the visualization of the characteristic motility of `Trophozoites` and `Larvae`.
  - Allows the appreciation of the bile-staining properties of `Helminthic Eggs`.
- **Disadvantages:**
  - Nuclear details and internal structures are not clearly visible, making exact species identification challenging.

**2. Iodine Mount**
Prepared by mixing the specimen with a drop of iodine solution. Commonly used iodine solutions include `Lugol's iodine, `D'Antoni's iodine, and `Dobell's iodine.

- **Advantages:**
  - Stains the Glycogen vacuoles (which appear brown) and delineates the nuclei of `Protozoan Cysts`, aiding in precise species identification.
  - Stains starch cells (which appear blue-black) to differentiate them from parasites.
- **Disadvantages:**
  - Iodine kills the organisms, permanently destroying the motility of `Trophozoites` and `Larvae`.

### Clinical Applications by Specimen Type

#### 1. Fecal Examination (Stool Wet Mount)

A direct wet mount is the cornerstone of stool microscopy for diagnosing gastrointestinal infections.

- **Parasitic Elements:** Detects `Protozoan Cysts`, `Trophozoites` (e.g., _Entamoeba histolytica_, _Giardia lamblia_), `Helminthic Eggs`, and `Larvae`.
- **Cellular Elements:** Identifies `Pus cells (indicative of inflammatory diarrhea) and `Red Blood Cells (indicative of dysentery).
- **Crystals:** Visualizes `Charcot Leyden crystals (diamond-shaped breakdown products of eosinophils), which are associated with amoebic dysentery, ascariasis, and allergic responses.
- **Artifacts/Normal Flora:** Differentiates parasites from plant fibers, muscle fibers, pollen grains, and yeast cells.

#### 2. Cerebrospinal Fluid (CSF)

- **Amoebic Meningoencephalitis:** A direct wet mount of uncentrifuged or gently centrifuged CSF is used to detect the actively motile `Trophozoites` of Free-living amoebae such as [[Naegleria fowleri]] and [[Acanthamoeba]].
- **Other Parasites:** It can also identify Trypanosomes and the larvae of `Angiostrongylus cantonensis.

#### 3. Blood Specimen

- A drop of capillary blood covered with a coverslip is examined under low power to detect [[Lymphatic Filariasis|Microfilariae]] and `Trypanosomes` based on their vigorous, serpentine motility.

#### 4. Urogenital Specimens

- **Vaginal/Urethral Discharge:** Used for the immediate detection of the jerky motility of [[Trichomonas vaginalis]] trophozoites.
- **Bacterial Vaginosis:** A wet mount is utilized to identify `Clue cells (vaginal epithelial cells densely coated with gram-variable coccobacilli, primarily [[Gardnerella vaginalis]]), which is a hallmark diagnostic feature.
- **Urine:** Evaluates for the presence of `Pus cells`, `Epithelial cells, `Red Blood Cells`, and `Trichomonas vaginalis`.

#### 5. Demonstration of Bacterial Motility

- **[[Hanging drop preparation]]:** A specialized variation of the wet mount used to observe the true motility of bacteria (e.g., darting motility of _Vibrio cholerae_) while avoiding the rapid drying out of the fluid and differentiating true motility from Brownian motion.
- **Spirochetes:** Unstained wet preparations are crucial for viewing delicate spirochetes (like _Treponema_ and _Leptospira_) via `Dark ground microscopy or `Phase contrast microscopy.

---

**Mnemonic to Remember Stool Wet Mount Findings:**
**C-O-M-P-A-C-T**

- **C**ellular elements (RBCs, Pus cells)
- **O**va (Helminthic eggs)
- **M**otility (Trophozoites, Larvae)
- **P**arasitic cysts
- **A**rtifacts (Pollen, Fibers)
- **C**harcot Leyden crystals
- **T**rophozoites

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
