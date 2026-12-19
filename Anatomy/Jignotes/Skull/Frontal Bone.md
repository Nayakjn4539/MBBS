---
status: pending
tags: []
subject: Anatomy
topic: Skull
up: 1045
---
### The Frontal Bone
The frontal bone is a single, unpaired, pneumatic bone that forms the anterior portion of the neurocranium, specifically shaping the forehead, the vast majority of the orbital roofs, and the majority of the floor of the [[anterior cranial fossa]]. 

### Anatomical Position
To hold the frontal bone in its correct anatomical position:
*   The large, flat, and convex **squamous part** is directed vertically and forwards.
*   The two thin, horizontal **orbital plates** project backwards.
*   The irregular **nasal part** is directed forwards and downwards between the orbital plates.

> [!warning] Diagram Alert
> anterior and inferior view of the frontal bone highlighting the squamous orbital and nasal parts

### Parts of the Frontal Bone
The frontal bone is structurally divided into three main portions: the squamous part, the orbital part, and the nasal part.

#### 1. Squamous Part
This is the largest, vertically oriented region that forms the forehead. It features an outer (external) and an inner (internal) surface.

**Outer Surface:**
*   It is smooth and convex.
*   **Frontal tuberosity (eminence):** A low rounded elevation on each side, particularly prominent in females and children.
*   **Superciliary arches:** Rounded, curved elevations situated just above the medial part of each orbit, overlying the frontal air sinuses. They are better marked in males.
*   **Glabella:** The smooth, median elevation connecting the two superciliary arches.
*   **Supraorbital margin:** Forms the upper boundary of the orbital opening, featuring the **supraorbital notch (or foramen)** at the junction of its medial one-third and lateral two-thirds.
*   **Zygomatic process:** A stout downward projection that articulates with the zygomatic bone at the frontozygomatic suture.
*   **Temporal line:** Arching backwards from the zygomatic process to form the superior and inferior temporal lines.
*   **Metopic suture:** The midline suture separating the two halves of the frontal bone during early life, which normally fuses at 6 years of age but occasionally persists in adults.

**Inner Surface:**
*   Deeply concave and features markings produced by meningeal vessels and cerebral gyri.
*   **Sagittal sulcus:** A vertical groove in the upper midline that becomes progressively wider posteriorly, lodging the superior sagittal sinus.
*   **Frontal crest:** A sharp median ridge extending downwards from the sagittal sulcus. It gives attachment to the [[falx cerebri]].
*   **Foramen caecum:** Located at the lower end of the frontal crest (at its articulation with the ethmoid bone), transmitting an emissary vein from the upper part of the nose to the superior sagittal sinus.

#### 2. Orbital Parts (Plates)
These are two thin, triangular, horizontal plates that consist entirely of compact bone, forming the roofs of the orbits and the floor of the anterior cranial fossa.
*   **Ethmoidal notch:** A wide, U-shaped gap separating the two orbital plates, which accommodates the cribriform plate of the ethmoid bone.
*   **Inferior (Orbital) Surface:** Smooth and concave. It presents the **lacrimal fossa** anterolaterally (housing the lacrimal gland) and the **trochlear fovea (spine)** anteromedially (providing attachment for the fibrocartilaginous pulley of the superior oblique muscle).
*   **Superior (Cerebral) Surface:** Convex and marked by prominent reciprocal impressions corresponding to the gyri of the frontal lobes of the brain.

#### 3. Nasal Part
This is the small, irregular, central portion located between the two supraorbital margins.
*   It articulates with the nasal bones, the frontal processes of the maxillae, and the lacrimal bones.
*   **Nasion:** The median point at the root of the nose where the internasal suture meets the frontonasal suture.

### Frontal Air Sinuses
The frontal bone is a pneumatic bone containing paired, irregular air-filled cavities within its squamous part, deep to the superciliary arches.
*   They are typically asymmetrical and separated by a bony interfrontal septum.
*   **Functions:** They reduce the overall weight of the skull, maintain the humidity of inspired air, and impart resonance to the voice.
*   **Development:** They are rudimentary or absent at birth, develop well between 7 and 8 years of age, but reach their full size only after puberty.

### Articulations
| Region of Frontal Bone | Articulating Bone | Articulation/Suture Name |
| :--- | :--- | :--- |
| **Parietal margin** | Parietal bones | Coronal suture |
| **Zygomatic process** | [[Zygomatic bone]] | Frontozygomatic suture |
| **Nasal margin** | Nasal bones | Frontonasal suture |
| **Nasal margin** | Maxilla (frontal process) | Frontomaxillary suture |
| **Orbital plates (posterior)**| Sphenoid (lesser wing) | Sphenofrontal suture |
| **Ethmoidal notch margins** | Ethmoid bone | Frontoethmoidal articulation|

### Ossification
*   **Type:** Intramembranous ossification (a quick one-stage process involving membrane to bone conversion).
*   **Centers:** Two primary centers appear during the 8th week of intrauterine life near the sites of the future frontal eminences.
*   **At Birth:** The frontal bone exists as two separate halves divided by the metopic suture.
*   **Fusion:** The metopic suture typically fuses completely by 6 years of age, but remnants of this suture can persist in 3% to 8% of adult individuals.

### Clinical Anatomy
*   **Sinusitis:** The frontal sinuses can frequently get infected (frontal sinusitis), leading to persistent, thick purulent discharge and headache. The pain of frontal sinusitis is classically referred to the forehead. Severe infection may cause secondary edema of the eyelids.
*   **Anterior Cranial Fossa Fractures:** Fractures involving the orbital plates can lead to cerebrospinal fluid (CSF) rhinorrhea (leakage of CSF through the nose). It may also cause bleeding into the eyelids, producing a clinical sign known as a "black eye." The black eye occurs because the frontalis muscle lacks bony origin, allowing blood to seep freely into the eyelid tissue.
*   **Caput Succedaneum:** Soft tissue swelling over the cranial vault, sometimes over the frontal bone, due to capillary rupture during vaginal delivery. It typically resolves normally within a few days of postnatal life.

> **Mnemonic for the bones articulating with the Frontal Bone:**
> *“**P**lease **S**ave **E**very **Z**ebra, **M**y **N**ephew **L**ikes them!”*
> **P**arietal, **S**phenoid, **E**thmoid, **Z**ygomatic, **M**axilla, **N**asal, **L**acrimal.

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
