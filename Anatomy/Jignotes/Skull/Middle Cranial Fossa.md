---
status: pending
tags: []
subject: Anatomy
topic: Skull
up: 1055
---
# Middle Cranial Fossa

The middle cranial fossa is a butterfly-shaped, central depression in the floor of the cranial cavity. It is deeper than the anterior cranial fossa and is composed of a narrow median part and two expanded lateral parts. 

#### Boundaries
*   **Anterior:** Free posterior border of the lesser wing of the sphenoid, the anterior clinoid processes, and the anterior margin of the sulcus chiasmaticus.
*   **Posterior:** Superior border of the petrous temporal bone laterally, and the dorsum sellae of the sphenoid bone medially.
*   **Lateral:** Greater wing of the sphenoid, squamous part of the temporal bone, and inferior portions of the parietal bone.
*   **Floor:** Formed by the body and greater wings of the sphenoid, and the squamous and petrous parts of the temporal bones.

> [!warning] Diagram Alert
> superior view of the base of the skull highlighting the boundaries and foramina of the middle cranial fossa

#### Subdivisions and Key Features
The middle cranial fossa is divided into a median area and two expansive lateral areas.

##### 1. Median Area 
The median area is formed by the body of the sphenoid bone and features the *sella turcica* (Turkish saddle). From anterior to posterior, it presents:
*   **Sulcus Chiasmaticus (Chiasmatic Groove):** A transverse groove that leads laterally to the optic canals.
*   **Tuberculum Sellae:** An elevation located just behind the sulcus chiasmaticus.
*   **Hypophyseal fossa:** A deep central depression that lodges the pituitary gland (hypophysis cerebri).
*   **Dorsum Sellae:** A transverse, upward-projecting plate of bone forming the back of the saddle. Its superolateral angles are expanded to form the *posterior clinoid processes*.

##### 2. Lateral Areas
The lateral areas are deep and heavily grooved, primarily lodging the [[temporal lobe]] of the cerebral hemispheres. 
*   **Greater Wing of Sphenoid:** Forms the anterior and lateral portions of the floor. It features several vital foramina that serve as major exit/entry routes for cranial nerves and vessels.
*   **Anterior Surface of Petrous Temporal Bone:** Features the *trigeminal impression* (which lodges the trigeminal ganglion), the *arcuate eminence* (produced by the underlying superior semicircular canal), the *tegmen tympani* (the thin bony roof of the middle ear cavity), and the grooves and hiatuses for the greater and lesser petrosal nerves.

#### Major Foramina and Transmitting Structures

| Foramen / Fissure | Location | Principal Structures Transmitted |
| :--- | :--- | :--- |
| **Optic Canal** | Lesser wing of sphenoid | Optic nerve (CN II), Ophthalmic artery |
| **Superior Orbital Fissure** | Between greater and lesser wings of sphenoid | Oculomotor nerve (CN III), Trochlear nerve (CN IV), Ophthalmic nerve (CN V1), Abducent nerve (CN VI), Ophthalmic veins |
| **Foramen Rotundum** | Greater wing of sphenoid | Maxillary nerve (CN V2) |
| **Foramen Ovale** | Greater wing of sphenoid | Mandibular nerve (CN V3), Lesser petrosal nerve, Accessory meningeal artery, Emissary veins |
| **Foramen Spinosum** | Greater wing of sphenoid | Middle meningeal artery and vein, Meningeal branch of mandibular nerve |
| **Foramen Lacerum** | Junction of sphenoid, apex of petrous temporal, and basiocciput | Internal carotid artery (passes across its superior aspect), Greater petrosal nerve |

#### Mnemonics
*   **Sequence of foramina in the greater wing of the sphenoid** (from anterior to posterior): **R**oast **O**ranges **S**lowly (**R**otundum, **O**vale, **S**pinosum).
*   **Structures passing through Foramen Ovale:** **MALE**
    *   **M**andibular nerve
    *   **A**ccessory meningeal artery
    *   **L**esser petrosal nerve
    *   **E**missary vein

#### Clinical Anatomy
*   **Basilar Skull Fractures:** The base of the skull is structurally fragile. Fractures often run along the lines of least resistance, frequently involving the middle cranial fossa. If the fracture extends through the *tegmen tympani*, the tympanic membrane may tear, leading to leakage of cerebrospinal fluid (CSF) and blood through the external acoustic meatus (CSF otorrhea).
*   **Extradural Hemorrhage:** The anterior branch of the middle meningeal artery runs deep to the *pterion* (the thin junction of frontal, parietal, temporal, and sphenoid bones). Blunt trauma to the side of the head can easily rupture this artery, causing a life-threatening extradural (epidural) hematoma that compresses the motor area of the cerebral cortex.
*   **Pituitary Tumors:** Enlargement of the pituitary gland (e.g., adenoma) expands out of the hypophyseal fossa. Upward expansion typically compresses the optic chiasma, producing visual field deficits, classically *bitemporal hemianopia*.
*   **[[Cavernous sinus]] Thrombosis:** The cavernous sinuses lie on either side of the body of the sphenoid within the middle cranial fossa. Infections originating from the "danger area of the face" can spread via emissary veins to the cavernous sinus, leading to thrombosis. This classically presents with palsies of the cranial nerves running within its lateral wall and center (CN III, IV, V1, V2, and VI).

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
