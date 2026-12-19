---
status: pending
tags: []
subject: Anatomy
topic: Skull
up: 1043
---
# Parietal Bone

The parietal bones are paired, roughly quadrilateral-shaped bones that form the large majority of the roof and sides of the cranial vault (skull cap). They are convex externally and concave internally.

#### Side Determination

To determine the correct side of a parietal bone, hold it in anatomical position by observing the following features:

- **Outer surface:** Must be convex and smooth.
- **Inner surface:** Must be concave, prominently displaying vascular markings.
- **Anteroinferior angle:** Must be sharp and pointed. Internally, it displays a prominent groove for the anterior division of the middle meningeal artery.

> [!warning] Diagram Alert
> outer and inner surfaces of the parietal bone highlighting its borders, angles, and distinct vascular markings

#### Anatomical Features

The parietal bone is described by its two surfaces, four borders, and four angles.

##### Surfaces

- **Outer Surface (Convex):**
  - **_Parietal tuber (eminence):_** This is the area of maximum convexity located centrally on the outer surface. It marks the site where ossification begins and is a common site of skull fracture.
  - **_Parietal foramen:_** Located near the superior (sagittal) border, approximately 2.5 to 4 cm in front of the lambda. It transmits an emissary vein from the veins of the scalp to the [[superior sagittal sinus]].
  - **_Temporal lines:_** Faint superior and inferior temporal lines arch across the lower half of the bone, providing attachment for the temporalis fascia and temporalis muscle.
- **Inner Surface (Concave):**
  - Features shallow impressions of the underlying cerebral gyri.
  - Displays a network of deep, branching grooves for the middle meningeal vessels which radiate upward and backward from the anteroinferior angle.
  - Along the superior margin lies a half-groove which, when articulated with the opposite parietal bone, forms the sagittal sulcus that lodges the superior sagittal sinus.

##### Borders and Articulations

| Border                    | Characteristic               | Articulation/Suture                                                                       |
| :------------------------ | :--------------------------- | :---------------------------------------------------------------------------------------- |
| **Superior (Sagittal)**   | Thickest and deeply serrated | Articulates with the opposite parietal bone to form the **sagittal suture**.              |
| **Inferior (Squamous)**   | Thin, sharp, and bevelled    | Articulates with the squamous part of the temporal bone to form the **squamous suture**.  |
| **Anterior (Frontal)**    | Prominently serrated         | Articulates with the frontal bone to form the **coronal suture**.                         |
| **Posterior (Occipital)** | Deeply denticulated          | Articulates with the squamous part of the occipital bone to form the **lambdoid suture**. |

##### Angles

| Angle                           | Location                                  | Key Feature / Relation                                                                                                                    |
| :------------------------------ | :---------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------- |
| **Anterosuperior (Frontal)**    | Junction of coronal and sagittal sutures  | Corresponds to the bregma (site of the anterior fontanelle).                                                                              |
| **Anteroinferior (Sphenoidal)** | Junction of coronal and squamous sutures  | Pointed and heavily grooved internally by the anterior division of the middle meningeal artery. Forms a critical part of the pterion. |
| **Posterosuperior (Occipital)** | Junction of sagittal and lambdoid sutures | Corresponds to the lambda (site of the posterior fontanelle).                                                                             |
| **Posteroinferior (Mastoid)**   | Junction of squamous and lambdoid sutures | Articulates with the mastoid part of the temporal bone (parietomastoid suture); internally bears a shallow groove for the sigmoid sinus.  |

#### Ossification

The parietal bone develops entirely via intramembranous ossification. It ossifies from two primary centers that appear at the site of the future parietal eminence during the 8th week of fetal development, radiating concentrically toward the margins.

#### Clinical Anatomy

- **Skull Vault Fractures:** Due to its broad, exposed position and the fact that the inner table is thinner and more brittle than the outer table, the parietal area of the vault is one of the most common sites for skull fractures.
- **Extradural Hemorrhage:** A fracture traversing the thin anteroinferior angle (pterion) can rupture the underlying middle meningeal artery, leading to a rapid and life-threatening accumulation of blood between the skull and dura mater.
- **Caput Succedaneum:** During childbirth, pressure on the fetal head can cause a soft tissue swelling on the scalp (rupture of capillaries) commonly overlaying the parietal bones, which usually resolves normally in postnatal life.

**Mnemonic for Angles of the Parietal Bone:**
***F*ast *S*urgeons *O*perate *M*edically**

- **F**rontal (Anterosuperior)
- **S**phenoidal (Anteroinferior)
- **O**ccipital (Posterosuperior)
- **M**astoid (Posteroinferior)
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
