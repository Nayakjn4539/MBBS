---
status: pending
tags: []
subject: Anatomy
topic: Skull
up: 1047
---
# Sphenoid Bone

The Sphenoid bone is a complex, unpaired, bat-shaped or butterfly-shaped bone situated centrally at the base of the skull, forming a junction between the frontal, temporal, and occipital bones. It is unique as it articulates with all other cranial bones and contributes to the floor of the middle cranial fossa, the lateral wall of the skull, and the walls of the orbits.

It undergoes mixed ossification: developing partly in membrane and partly in cartilage. 

The sphenoid bone consists of four primary parts:
1. **Body** (central portion)
2. **Two Lesser Wings** (projecting anterolaterally)
3. **Two Greater Wings** (projecting laterally and superiorly)
4. **Two Pterygoid Processes** (projecting inferiorly)

> [!warning] Diagram Alert
> Anatomical features of the Sphenoid bone from superior and anterior views

---

### 1. Body of the Sphenoid
The cuboidal body of the sphenoid sits centrally and is hollowed out by the two **sphenoidal air sinuses**, which are separated by a midline septum and open into the sphenoethmoidal recess of the nasal cavity. 

The body has six surfaces:
*   **Superior (Cerebral) Surface**: Forms the central part of the middle cranial fossa. From anterior to posterior, it presents:
    *   *Jugum sphenoidale*: A flat area articulating with the cribriform plate of the ethmoid.
    *   *Sulcus chiasmaticus (Optic groove)*: A transverse groove leading laterally to the optic canals.
    *   *Tuberculum sellae*: The anterior elevation of the sella turcica.
    *   *Sella turcica (Hypophyseal fossa)*: A deep depression that lodges the [[Pituitary gland]] (hypophysis cerebri).
    *   *Dorsum sellae*: The square plate of bone forming the posterior boundary of the sella turcica, containing the **posterior clinoid processes** at its superolateral angles.
*   **Inferior Surface**: Features the rostrum of the sphenoid, the sphenoidal conchae, and the vaginal processes of the medial pterygoid plate.
*   **Posterior Surface**: Slopes directly to articulate with the basilar part of the occipital bone (basiocciput), fusing to form the clivus.
*   **Lateral Surfaces**: Marked by a broad **carotid sulcus** (groove) that accommodates the internal carotid artery and the [[Cavernous sinus]]. 

### 2. Lesser Wings
The lesser wings project laterally from the anterosuperior aspect of the body. 
*   **Medial Attachments**: Each lesser wing attaches to the body by two roots: an anterior (upper) root and a posterior (lower) root. The **optic canal** is enclosed between these two roots. 
*   **Features**: The posterior free margin of the lesser wing separates the anterior cranial fossa from the middle cranial fossa and ends medially as a prominent projection called the **anterior clinoid process** (which gives attachment to the tentorium cerebelli).
*   **Inferiorly**: Forms the upper boundary of the superior orbital fissure.

### 3. Greater Wings
The strong greater wings curve laterally and upwards from the sides of the body.
*   **Superior (Cerebral) Surface**: Forms a large portion of the floor of the middle cranial fossa. It contains three highly important constant foramina: Foramen rotundum, foramen ovale, and foramen spinosum.
*   **Lateral Surface**: Divided by the horizontal *infratemporal crest* into an upper temporal surface (forming part of the temporal fossa) and a lower infratemporal surface (forming the roof of the infratemporal fossa).
*   **Posteriorly**: Presents the **spine of the sphenoid**, a sharp bony projection.

### 4. Pterygoid Processes
These processes project downwards from the junction of the body and the greater wings.
*   **Plates**: Each process divides inferiorly into a **medial pterygoid plate** and a **lateral pterygoid plate**, which are fused superiorly but separated inferiorly by the pterygoid fissure.
*   **Pterygoid Fossa**: A V-shaped interval situated between the medial and lateral plates posteriorly.
*   **Scaphoid Fossa**: A shallow depression on the upper part of the medial pterygoid plate.

---

### Important Foramina of the Sphenoid Bone

| Foramen/Fissure | Location | Key Structures Transmitted |
| :--- | :--- | :--- |
| **Optic Canal** | Between the two roots of the lesser wing | Optic nerve (CN II), Ophthalmic artery. |
| **Superior Orbital Fissure** | Between lesser and greater wings | Oculomotor (CN III), Trochlear (CN IV), Abducent (CN VI) nerves; Ophthalmic nerve (V1) branches; Superior ophthalmic vein. |
| **Foramen Rotundum** | Greater wing (anteriorly) | Maxillary nerve (V2). |
| **Foramen ovale** | Greater wing (posterolateral to rotundum) | Mandibular nerve (V3), Accessory meningeal artery, Lesser petrosal nerve, Emissary vein. |
| **Foramen Spinosum** | Greater wing (posterolateral to ovale) | Middle meningeal vessels, Meningeal branch of mandibular nerve. |

---

### Mnemonics for the Sphenoid Bone

**"Standing Room Only"** 
Use this to remember the exits of the three branches of the Trigeminal Nerve (CN V) through the sphenoid bone:
*   **S**tanding = **S**uperior orbital fissure (Ophthalmic nerve - V1)
*   **R**oom = Foramen **R**otundum (Maxillary nerve - V2)
*   **O**nly = Foramen **O**vale (Mandibular nerve - V3)

**"MALE"**
Use this to remember the contents of the **Foramen Ovale**:
*   **M**andibular nerve (V3)
*   **A**ccessory meningeal artery
*   **L**esser petrosal nerve
*   **E**missary vein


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
