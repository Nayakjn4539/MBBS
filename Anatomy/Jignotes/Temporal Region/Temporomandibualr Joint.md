---
status: pending
tags: []
subject: Anatomy
topic: Temporal Region
up: 1147
---
# Temporomandibualr Joint

### Temporomandibular Joint (TMJ)

The temporomandibular joint is a synovial joint of the condylar variety. It is also classified as a *complex joint* because its cavity is completely divided into two compartments by an intra-articular disc. 

#### Articular Surfaces
Unlike most typical synovial joints, the articular surfaces of the TMJ are covered by fibrocartilage (a persisting layer of proliferative cells) rather than hyaline cartilage.
*   **Upper Articular Surface**: Formed by the articular tubercle, the anterior part of the mandibular fossa, and the posterior non-articular part formed by the tympanic plate of the temporal bone.
*   **Lower Articular Surface**: Formed by the head (condyle) of the [[Mandible]].

> [!warning] Diagram Alert
> Sagittal section of the temporomandibular joint showing articular surfaces, articular disc, and joint compartments

#### The Articular Disc
An oval fibrous plate that acts as a cushion and shock absorber within the joint. 
*   **Shape**: Its superior surface is concavoconvex to fit the articular tubercle and mandibular fossa, while its inferior surface is concave to accommodate the head of the mandible.
*   **Division of Joint Cavity**: It divides the joint into an upper *meniscotemporal compartment* and a lower *meniscomandibular compartment*.
*   **Attachments**: The periphery of the disc is attached to the fibrous capsule. Anteriorly, it provides attachment to the tendon of the Lateral pterygoid muscle.
*   **Functions**: Stabilizes the condyle by filling the space between articular surfaces, increases the area of contact to distribute weight, and contains proprioceptive fibers to regulate joint movements.

#### Ligaments of the TMJ
Four main ligaments support and stabilize the joint.

| Ligament | Attachments & Key Features |
| :--- | :--- |
| **Fibrous Capsule** | Attached above to the articular tubercle and margins of the mandibular fossa, and below to the neck of the mandible. It is loose above the disc and tight below the disc. |
| **Lateral Temporomandibular Ligament** | Reinforces the lateral part of the capsule. Fibers run downwards and backwards from the articular tubercle to the posterolateral aspect of the neck of the mandible. |
| **Sphenomandibular ligament** | An accessory ligament derived from the remnant of *Meckel’s cartilage*. Attached superiorly to the spine of the sphenoid and inferiorly to the lingula of the mandibular foramen. |
| **Stylomandibular Ligament** | An accessory ligament representing a thickened band of the deep cervical fascia. Attached superiorly to the styloid process and inferiorly to the angle and posterior border of the mandible. |

#### Relations of the TMJ
The joint is intimately related to several major neurovascular structures and the parotid gland.

*   **Lateral**: Skin, superficial fascia, parotid gland, and temporal branches of the facial nerve.
*   **Medial**: Tympanic plate (separating the joint from the internal carotid artery), spine of the sphenoid, Auriculotemporal nerve, chorda tympani nerve, and the middle meningeal artery.
*   **Anterior**: Lateral pterygoid muscle, masseteric nerve, and masseteric artery.
*   **Posterior**: Parotid gland (separating the joint from the external auditory meatus), superficial temporal vessels, and the auriculotemporal nerve.

#### Blood and Nerve Supply
*   **Arterial Supply**: Derived mainly from branches of the superficial temporal and maxillary arteries.
*   **Nerve Supply**: Sensory innervation is provided by the auriculotemporal nerve and the masseteric nerve, both of which are branches of the mandibular nerve (V3).

#### Movements and Muscles Acting on the TMJ
Movements of the mandible usually occur simultaneously at both the right and left temporomandibular joints. The upper compartment permits *gliding/translatory* movements, while the lower compartment permits *hinge/rotational* movements.

| Movement | Description & Compartment | Principal Muscles Responsible |
| :--- | :--- | :--- |
| **Depression** (Opening mouth) | Condyle rotates on the disc in the lower compartment, then the disc and condyle glide forward in the upper compartment. | Lateral pterygoid, digastric (anterior belly), geniohyoid, and mylohyoid. (Gravity also assists). |
| **Elevation** (Closing mouth) | Reverse of depression. | Masseter, temporalis, medial pterygoid. |
| **Protrusion** | Disc and head glide forwards in the upper compartment. | Lateral and medial pterygoids of both sides acting together. |
| **Retraction** | Disc and head glide backwards in the upper compartment. | Posterior fibers of the temporalis muscle. |
| **Lateral/Chewing** | Side-to-side movements. One condyle rotates on a vertical axis while the other glides forward. | Medial and lateral pterygoids of the *opposite* side acting alternately. |

> [!warning] Diagram Alert
> Muscle vectors and direction of pull for the muscles of mastication acting on the mandible

> **Mnemonic for Opening vs. Closing the Mouth:**
> **"La"** = Jaw is open (Ahhh!) → **La**teral pterygoid opens the mouth.
> **"Me"** = Jaw is closed (Mmmm) → **Me**dial pterygoid closes the mouth.

#### Clinical Anatomy
*   **Dislocation of the Mandible**: During excessive opening of the mouth (e.g., a wide yawn or laughing), the head of the mandible may slip anteriorly beyond the articular tubercle into the infratemporal fossa, preventing the patient from closing their mouth. 
    *   *Reduction technique*: The physician depresses the jaw by pressing downwards with their thumbs placed on the patient's last molar teeth, while simultaneously elevating the chin.
*   **Articular Disc Derangement**: Overclosure, malocclusion, or trauma can lead to derangement of the Articular disc. This typically presents as a painful "clicking" or "popping" sound during movements of the jaw.
*   **Referred Pain**: Due to shared innervation by the auriculotemporal nerve, pain originating from the TMJ (or surrounding muscles) is frequently referred to the temple, ear, or side of the head.

#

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
