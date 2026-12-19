---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 243
---

# Acquisition of Adult form of Heart

### Formation of the Primitive Heart Tube

The development of the heart begins in the third week of intrauterine life. The heart is primarily derived from the splanchnopleuric mesoderm located in the cardiogenic area, cranial to the prochordal plate.

- Initially, bilateral angioblastic cords canalize to form two endothelial heart tubes.
- Due to lateral embryonic folding, these two tubes approximate and fuse in the midline to form a single primitive heart tube.
- The primitive heart tube is initially suspended in the [[pericardial cavity]] by the dorsal mesocardium, which soon degenerates to form the transverse sinus of pericardium.

### Dilatations of the Heart Tube

Before looping, the primitive heart tube develops a series of alternate dilatations and constrictions. From cranial (arterial) to caudal (venous), these dilatations are:

1.  **Truncus arteriosus**: The distal-most segment.
2.  **Conus cordis**: The middle portion of the original bulbus cordis.
3.  **Bulbus cordis** (Proximal part): Below the conus cordis.
4.  **Primitive ventricle**: The main ventricular chamber.
5.  **Primitive atrium**: The main atrial chamber.
6.  **Sinus venosus**: The venous end, which possesses a right horn and a left horn.

_Mnemonic to remember the cranial-to-caudal sequence:_
**T**all **C**ats **B**ite **P**retty **A**ctive **S**nakes
(Truncus arteriosus, Conus cordis, Bulbus cordis, Primitive ventricle, Primitive atrium, Sinus venosus)

> [!warning] Diagram Alert
> Schematic representation of the straight primitive heart tube showing its five major dilatations from the arterial to the venous end

### Cardiac Looping

Because the bulbus cordis and the primitive ventricle grow much faster than the other regions—and the tube is fixed at both its arterial and venous ends—the tube bends upon itself.

- The tube bends ventrally, caudally, and to the right, forming a U-shaped bulboventricular loop.
- This looping brings the primitive atrium and sinus venosus dorsal and cranial to the developing ventricles, aligning the chambers into their approximate adult anatomical positions.

### Septation of the Heart (Partitioning of Chambers)

The transformation of the single-lumen tube into a four-chambered adult heart involves the simultaneous formation of septa.

#### Partitioning of the Atria

The formation of the interatrial septum involves two main septa and two foramina:

1.  **Septum primum**: A sickle-shaped crest growing from the roof of the primitive atrium towards the endocardial cushions.
    - The gap between its lower edge and the cushions is the ostium primum.
    - Before the ostium primum closes, programmed cell death in the upper part of the septum primum creates a new opening, the ostium secundum.
2.  **Septum secundum**: A thicker, more rigid fold that grows on the right side of the septum primum.
    - It never completely divides the atria; it leaves an overlapping oval opening called the foramen ovale.
    - The remaining septum primum acts as a flap valve for the foramen ovale, allowing right-to-left blood flow during fetal life.

#### Partitioning of the Ventricles

The interventricular septum develops from two distinct components:

1.  **Muscular interventricular septum**: Grows upward from the floor of the primitive ventricle towards the endocardial cushions, leaving an interventricular foramen.
2.  **Membranous interventricular septum**: Closes the interventricular foramen. It is formed by the fusion of the right bulbar ridge, the left bulbar ridge, and the proliferating endocardial cushions.

> [!warning] Diagram Alert
> Cross-section of the developing heart detailing the formation of the interatrial and interventricular septa meeting at the endocardial cushions

#### Partitioning of the Outflow Tract

The truncus arteriosus and conus cordis are divided by the aorticopulmonary septum (spiral septum).

- Derived largely from [[neural crest cells]].
- The septum spirals 180 degrees as it descends, creating the intertwined anatomical relationship between the [[ascending aorta]] and the [[pulmonary trunk]].

### Embryological Derivatives of the Heart Chambers

| Embryological Structure            | Adult Derivative                                                                              |
| :--------------------------------- | :-------------------------------------------------------------------------------------------- |
| **Truncus arteriosus**         | Ascending aorta and pulmonary trunk                                                   |
| **Conus cordis**               | Outflow tracts: Infundibulum (right ventricle) and Aortic vestibule (left ventricle)  |
| **Bulbus cordis** (Proximal)   | Trabeculated part of the [[right ventricle]]                                                  |
| **Primitive ventricle**        | Trabeculated part of the [[left ventricle]]                                                   |
| **Primitive atrium**           | Rough/trabeculated parts of the [[right atrium]] and [[left atrium]] (including auricles) |
| **Sinus venosus** (Right horn) | Smooth part of right atrium (Sinus venarum)                                               |
| **Sinus venosus** (Left horn)  | [[Coronary sinus]] and oblique vein of left atrium                                            |
| **Pulmonary vein** (primitive) | Smooth part of the left atrium                                                            |

### Postnatal Changes: Transition to Adult Circulation

At birth, the cessation of placental blood flow and the onset of pulmonary respiration trigger dramatic changes in pressure, converting the fetal circulatory system into the adult form.

- **Closure of the Foramen Ovale**: Increased pulmonary blood flow raises left atrial pressure, pushing the septum primum against the septum secundum to functionally close the foramen ovale. It eventually fuses to form the fossa ovalis, while the edge of the septum secundum becomes the limbus fossa ovalis.
- **Obliteration of Fetal Vessels**: The sudden clamping of the [[umbilical cord]] and changes in oxygen tension cause the structural obliteration of specific fetal vascular shunts.

| Fetal Structure                   | Adult Remnant / Derivative                             |
| :-------------------------------- | :----------------------------------------------------- |
| Foramen ovale                 | Fossa ovalis                                       |
| Ductus arteriosus             | Ligamentum arteriosum                              |
| Ductus venosus                | [[Ligamentum venosum]]                                 |
| Umbilical vein (Left)         | [[Ligamentum teres hepatis]] (Round ligament of liver) |
| Umbilical arteries (Distal)   | Medial umbilical ligaments                         |
| Umbilical arteries (Proximal) | Superior vesical arteries                          |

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
