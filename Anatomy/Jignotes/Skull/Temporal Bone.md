---
status: pending
tags: []
subject: Anatomy
topic: Skull
up: 1042
---
# Temporal Bone

The temporal bone is a complex, paired bone situated at the sides and base of the cranial cavity. It lodges the structures of the internal and middle ear and articulates with the mandible to form the temporomandibular joint. 

> [!warning] Diagram Alert
> anatomical drawing showing the lateral and inferior views of the temporal bone outlining the squamous petromastoid tympanic and styloid parts
![inner view of skull](https://i.pinimg.com/736x/bb/b7/42/bbb74209903773fec090d2bcc3cfb388.jpg)
#### Parts of the Temporal Bone
The temporal bone is morphologically and developmentally divided into four distinct parts:
1.  **Squamous Part**
2.  **Petromastoid Part** (subdivided into Petrous and Mastoid parts)
3.  **Tympanic Part**
4.  **Styloid process**

##### 1. Squamous Part
The squamous part is a thin, plate-like structure directed upwards and laterally.
*   **Surfaces:** 
    *   *Outer (Temporal) Surface:* Smooth, forms part of the temporal fossa, and features a groove for the middle temporal artery just above the external acoustic meatus.
    *   *Inner (Cerebral) Surface:* Concave and marked by impressions of cerebral gyri and middle meningeal vessels.
*   **Processes and Articulations:**
    *   **Zygomatic Process:** A strong process directed forwards to articulate with the zygomatic bone, forming the zygomatic arch.
    *   **Mandibular Fossa:** Located inferiorly, its anterior part articulates with the head of the mandible to form the temporomandibular joint. 
    *   **Articular Tubercle:** Continuous with the anterior root of the zygoma, forming the anterior limit of the mandibular fossa.

##### 2. Petromastoid Part
Though morphologically a single element, it is clinically described in two regions:

**A. Mastoid Part:**
*   Located in the posterior region of the temporal bone.
*   **Mastoid Process:** A large, conical, downward-projecting prominence that appears during the second year of life.
*   **Mastoid Notch:** A deep groove located medial to the mastoid process, giving origin to the posterior belly of the digastric muscle.
*   **Occipital Groove:** Located medial to the mastoid notch, it lodges the occipital artery.
*   **Sigmoid Sulcus:** Found on the inner surface, it is a deep, curved groove that lodges the sigmoid venous sinus.

**B. Petrous part:**
The petrous (rock-like) part is the densest bone in the human body and is roughly triangular or pyramidal in shape. It houses the internal ear, middle ear, and the three ear ossicles (malleus, incus, and stapes) which are fully formed at birth.
*   **Apex:** Forms the posterolateral boundary of the foramen lacerum.
*   **Anterior Surface:** Forms the posterior boundary of the middle cranial fossa and presents the trigeminal impression, arcuate eminence, and the tegmen tympani (which contains the hiatus and groove for the greater and lesser petrosal nerves).
*   **Posterior Surface:** Faces the posterior cranial fossa and features the Internal acoustic meatus and the aqueduct of the vestibule.
*   **Inferior Surface:** Presents the lower opening of the carotid canal and the jugular fossa.
*   **Superior Border:** Grooved by the superior petrosal sinus and provides attachment to the tentorium cerebelli.

##### 3. Tympanic Part
The tympanic part is a curved, U-shaped plate of bone.
*   It forms the anterior wall, the floor, and the lower part of the posterior wall of the external acoustic meatus.

##### 4. Styloid Process
*   A long, slender, pointed process directed downwards, forwards, and medially.
*   It is located between the parotid gland and the internal jugular vein.
*   The base of the process is closely related to the [[Facial nerve]].
*   **Styloid Apparatus Attachments:** Gives attachment to three muscles (styloglossus, stylohyoid, stylopharyngeus) and two ligaments (stylohyoid, stylomandibular).

#### Important Foramina and Transmitting Structures

| Foramen/Canal | Location within Temporal Bone | Structures Transmitted |
| :--- | :--- | :--- |
| **Internal Acoustic Meatus** | Posterior surface of petrous part | Cranial nerves VII and VIII, labyrinthine vessels. |
| **External Acoustic Meatus** | Between squamous and tympanic parts | Air waves. |
| **Carotid Canal** | Inferior surface of petrous part | Internal carotid artery, sympathetic plexus. |
| **Jugular Foramen** | Between petrous part and occipital bone | Cranial nerves IX, X, XI, and the internal jugular vein. |
| **Stylomastoid Foramen** | Posterior to the root of the styloid process | Facial nerve, stylomastoid branch of posterior auricular artery. |
| **Mastoid Canaliculus** | Lateral wall of jugular fossa | Auricular branch of the vagus nerve (Arnold's nerve). |
| **Tympanic Canaliculus** | Between jugular fossa and carotid canal | Tympanic branch of the glossopharyngeal nerve (Jacobson's nerve). |
| **Mastoid Foramen** | Near the occipitomastoid suture | Mastoid emissary vein, meningeal branch of occipital artery. |

#### Foetal and Neonatal Peculiarities of the Temporal Bone
*   At birth, the temporal bone elements (squamous, petrous, tympanic) are separate, except for the commencing union of the tympanic part with the squamous and petrous parts.
*   **Mastoid process is absent:** It only begins to develop and appear during the second year of life.
*   **External acoustic meatus is short and straight:** The bony portion is entirely unossified and is represented only by a fibro-cartilaginous plate.
*   **Tympanic membrane position:** Due to the absence of the mastoid process, the tympanic membrane faces more downwards than laterally.
*   **Exposed Stylomastoid Foramen:** Because the mastoid portion is flat, the stylomastoid foramen is highly exposed on the lateral surface of the skull, placing the facial nerve at significant risk of injury during forceps delivery or superficial surgical incisions in neonates.

#### Mnemonic
**Bones of the Middle Ear (Housed in Petrous Temporal Bone)**
**MISs**
*   **M**alleus
*   **I**ncus
*   **S**tapes (and **S**tapedius muscle)

**Styloid Apparatus Attachments**
Remember **"3 Muscles and 2 Ligaments"**: 
*   *Muscles:* Stylo-**G**lossus, Stylo-**H**yoid, Stylo-**P**haryngeus.
*   *Ligaments:* Stylo-**H**yoid, Stylo-**M**andibular.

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
