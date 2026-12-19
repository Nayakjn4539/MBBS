---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 245
---

# Development of Septum of Heart

### Development of Heart Septa

The septation of the embryonic heart occurs roughly between the 5th and 8th weeks of intrauterine life. The primitive heart tube, which is formed from the splanchnopleuric mesoderm, initially consists of a single continuous chamber that must be partitioned into the definitive four-chambered heart.

> [!warning] Diagram Alert
> flowchart showing the overall embryological timeline of heart septation from the single heart tube to the four-chambered heart

#### 1. Septation of the Atrioventricular (AV) Canal

The separation of the primitive atrium from the primitive ventricle is achieved by the formation of the septum intermedium.

- **Formation:** Two masses of tissue called AV endocardial cushions (dorsal/inferior and ventral/superior) appear at the junction of the atrium and ventricle.
- **Fusion:** These cushions grow toward each other and fuse in the midline, creating a rigid structure known as the septum intermedium.
- **Result:** This fusion divides the common atrioventricular canal into the right and left atrioventricular orifices.

#### 2. Formation of the Interatrial Septum

The atrial chamber is divided into the right and left atria by the sequential development of two overlapping septa: the septum primum and the septum secundum.

- **Septum Primum:**
  - A sickle-shaped fold arises from the roof of the primitive atrium and grows downwards toward the septum intermedium.
  - The temporary gap between the descending margin of the septum primum and the septum intermedium is called the foramen primum (or ostium primum).
  - Before the foramen primum completely closes, programmed cell death (apoptosis) in the upper part of the septum primum creates a new opening called the foramen secundum.
  - Finally, the lower edge of the septum primum fuses with the septum intermedium, closing the foramen primum.
- **Septum Secundum:**
  - A second, thicker crescent-shaped fold, the septum secundum, begins to grow from the right side of the septum primum towards the septum intermedium.
  - It overlaps the upper margin of the septum primum but never forms a complete partition.
  - The oblique, flap-like passageway left between the septum primum and septum secundum is the foramen ovale.
- **Fetal vs. Postnatal Changes:**
  - During fetal life, the foramen ovale allows oxygenated blood from the placenta to shunt directly from the [[right atrium]] to the [[left atrium]].
  - After birth, pulmonary circulation commences, increasing pressure in the left atrium. This pressure pushes the flexible septum primum against the rigid septum secundum, leading to their functional and eventual anatomical fusion, obliterating the foramen ovale.

| Embryonic Structure | Adult Remnant in Right Atrium            |
| :------------------ | :--------------------------------------- |
| Septum primum   | Floor of the fossa ovalis            |
| Septum secundum | Limbus fossa ovalis (Annulus ovalis) |

#### 3. Formation of the Interventricular Septum

The division of the common ventricular chamber into right and left ventricles is a complex process involving three distinct developmental sources.

- **Muscular Part:**
  - As the ventricles rapidly expand and balloon out, their medial walls approximate and merge to form a median muscular ridge growing from the floor of the common ventricular chamber.
  - This ridge grows upwards but does not reach the septum intermedium, leaving an opening known as the interventricular foramen.
- **Membranous Part:**
  - The closure of the interventricular foramen forms the membranous part of the septum.
  - It is formed by tissue proliferation from the AV cushions (septum intermedium) and the downward growth of the bulbar septum (from the conus).
  - The membranous part of the septum has contributions from [[neural crest cells]].

> [!warning] Diagram Alert
> coronal section of the developing heart illustrating the upward growth of the muscular interventricular septum and downward growth of the bulbar septum closing the interventricular foramen

#### 4. Septation of the Outflow Tract (Aorticopulmonary Septum)

The cranial-most part of the heart tube is the truncus arteriosus, which must be partitioned to separate the systemic and pulmonary circulations.

- **Spiral Septum Formation:** Two mesenchymal ridges, the right superior and left inferior truncus swellings (cushions), appear in the truncus arteriosus.
- **Neural Crest Contribution:** Neural crest cells migrate from the pharyngeal arches into these outflow cushions to form the major parts of the truncus arteriosus wall.
- **Fusion and Spiraling:** These cushions grow towards each other and fuse to form the aorticopulmonary septum (or spiral septum). The septum twists 180 degrees as it descends, ensuring that the [[pulmonary trunk]] arises from the [[right ventricle]] (lying ventral to the aorta below) and the [[ascending aorta]] arises from the [[left ventricle]] (lying to the left above).

#### 5. Congenital Anomalies Related to Heart Septation

Errors during the septation phases lead to significant congenital heart diseases.

- **Atrial Septal Defect (ASD):** Incomplete fusion or development of the interatrial septa.
  - _Ostium Secundum Defect:_ Failure of the septum secundum to adequately cover the foramen secundum.
  - _Ostium Primum Defect:_ Failure of the septum primum to fuse with the AV endocardial cushions.
  - _Patent Foramen Ovale:_ The anatomical fusion fails. If there is no pressure gradient, it is often just a "probe patency" and asymptomatic.
- **[[Ventricular Septal Defect]] (VSD):** The most common congenital heart anomaly. It most frequently occurs due to a failure in the formation of the membranous part of the interventricular septum (improper fusion of the bulbar ridges and endocardial cushions).
- **Patent Truncus Arteriosus:** Failure of the spiral septum to form at all, leaving a single common arterial trunk that receives blood from both ventricles.
- **Fallot's Tetralogy:** A classic combination of four defects primarily driven by the unequal division of the truncus arteriosus (anterior displacement of the aorticopulmonary septum).

> **Mnemonic for Fallot's Tetralogy:** **PROVe**
>
> - **P**ulmonary stenosis
> - **R**ight ventricular hypertrophy
> - **O**verriding of the aorta
> - **Ve**ntricular septal defect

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
