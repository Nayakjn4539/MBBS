---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 165
---
# Gastrulation
Gastrulation is the fundamental embryological process characterized by the formation of the [[primitive streak]], the endoderm, and the [[intraembryonic mesoderm]]. It transforms the bilaminar embryonic disc into a trilaminar germ disc, establishing the three primary germ layers that give rise to all tissues and organs of the human body. 
*   **Timing:** Occurs during the 3rd week of intrauterine life in a cranio-caudal sequence.
*   **Precursor:** All three definitive germ layers are derived entirely from the epiblast.

---

### The Primitive Streak
The appearance of the primitive streak officially marks the onset of gastrulation. 
*   On the 15th day of gestation, pluripotent epiblast cells actively migrate and invaginate between the ectoderm and endoderm. 
*   This migration forms a narrow median groove with raised lateral margins, which is identified as the primitive streak.
*   The cranial end of the primitive streak enlarges to form the primitive knot (or primitive node).
*   A central depression appears within the primitive knot known as the blastopore or primitive pit.
*   The primitive streak acts as the primary organizer^[exerts morphogenetic stimulus on adjacent part] of the embryo, inducing the formation of the [[notochord]] and the intraembryonic mesoderm.
*   **Fate:** It typically regresses at the end of the 3rd week and completely disappears by the 26th day of development.

> [!warning] Diagram Alert
> Formation of the primitive streak on the epiblast surface, highlighting the primitive node and pit

---

### Formation of the Three Germ Layers
As the pluripotent cells of the epiblast migrate through the primitive streak, they undergo transformation and positional shifts to establish the three definitive layers:

| Germ Layer | Formation Process |
| :--- | :--- |
| **Endoderm** | Invaginating epiblast cells completely replace the underlying hypoblast cells. |
| **Intraembryonic Mesoderm** | Cells migrate and settle laterally and cranially between the newly formed endoderm and the remaining epiblast. |
| **Ectoderm** | The remaining cells of the epiblast that do not invaginate form the definitive outer layer. |

---

### Formation of the Notochord
The notochord defines the cranio-caudal axis of the embryo and is crucial for subsequent neural development.
1.  Cells in the primitive knot multiply and migrate cranially in the midline, forming a solid cord called the notochordal process (or head process) that reaches the prochordal plate.
2.  The cavity of the blastopore extends into this process, converting it into a hollow tube called the notochordal canal.
3.  The cells on the floor of the notochordal canal temporarily fuse with the underlying endoderm and then separate, eventually reorganizing into a solid rod of cells known as the definitive notochord.
4.  **Functions:** It acts as a secondary organizer, inducing the overlying ectoderm to form the neural plate (initiating [[neurulation]]).
5.  **Fate:** The notochord mostly disappears after development, but small remnants persist in the adult as the nucleus pulposus of the intervertebral discs and the apical ligament of dens.

---

### Subdivisions of Intraembryonic Mesoderm
The newly formed intraembryonic mesoderm extends outward and subdivides into three distinct longitudinal columns on either side of the notochord and [[neural tube]].

*   **[[Paraxial mesoderm]] (Medial):** Thickened column adjacent to the notochord. It undergoes segmentation to form somites and somitomeres, which give rise to the axial skeleton, skeletal muscle, and dermis of the skin.
*   **[[Intermediate mesoderm]] (Middle):** A narrow strip connecting paraxial and lateral plate mesoderm. It differentiates into the structures of the urogenital system (kidneys, gonads, and their ducts).
*   **[[Lateral plate mesoderm]] (Lateral):** A thinner lateral layer that subsequently splits into two layers (somatic/parietal and splanchnic/visceral), creating a cavity between them known as the [[intraembryonic coelom]].

> **Mnemonic for Mesoderm Subdivisions:** 
> *Think of your body from inside to outside:* **P I L** 
> **P**araxial (closest to axis)
> **I**ntermediate (in the middle)
> **L**ateral plate (furthest to the side)

> [!warning] Diagram Alert
> Cross-section of the trilaminar embryonic disc demonstrating the paraxial, intermediate, and lateral plate mesoderm flanking the notochord

---

### Clinical Correlates & Developmental Anomalies
The embryo is highly vulnerable to teratogens during the 3rd week (gastrulation period) because the primitive streak and its derivatives are actively forming and migrating.

| Clinical Condition | Pathogenesis / Embryological Basis |
| :--- | :--- |
| **Sacrococcygeal teratoma** | A large tumor arising from the persistence of pluripotent cells of the primitive streak at the caudal end of the embryo. It is the most common tumor in newborns and can be malignant. |
| **Caudal dysgenesis (Sirenomelia)** | Caused by a deficiency of intraembryonic mesoderm migration in the caudal part of the embryo. Results in fused lower limbs ("mermaid syndrome") and severe anomalies of the urogenital system and lumbosacral vertebrae. Common in mothers with diabetes. |
| **Chordoma** | A malignant bone tumor originating from the remnants of the notochord. Typically arises at the cranial or caudal ends of the embryonic neural axis. |
| **Holoprosencephaly** | Failure of midline structural development, leading to a small forebrain, fused lateral ventricles, and closely placed eyes (hypertelorism or cyclopia). Can be induced by high maternal alcohol consumption. |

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
