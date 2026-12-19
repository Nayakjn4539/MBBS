---
status: pending
tags: []
subject: Anatomy
topic: Temporal Region
up: 1140
---
# Lateral Pterygoid

### Lateral Pterygoid Muscle

The lateral pterygoid is a short, thick, conical muscle of mastication that is situated deep within the [[Infratemporal fossa]]. It is universally regarded as the **"key muscle"** of this region because its anatomical relations provide a roadmap to the layout of surrounding neurovascular structures. It develops from the mesoderm of the first pharyngeal arch.

#### Attachments, Nerve Supply, and Actions

| Feature | Description |
| :--- | :--- |
| **Origin** | Arises via two heads: <br>• **Upper head:** Originates from the infratemporal surface and crest of the greater wing of the sphenoid bone. <br>• **Lower head:** Originates from the lateral surface of the lateral pterygoid plate of the sphenoid bone. |
| **Insertion** | The fibers run backward and laterally to insert into: <br>• The pterygoid fovea on the anterior aspect of the neck of the mandible. <br>• The articular disc and capsule of the Temporomandibular joint. |
| **Nerve Supply** | A branch from the anterior trunk of the Mandibular nerve. |
| **Actions** | • *Depression of mandible:* It is the main muscle that depresses the mandible to open the mouth, assisted by the suprahyoid muscles and gravity. <br>• *Protrusion:* Both lateral and medial pterygoids contract simultaneously to protrude the mandible. <br>• *Side-to-side (chewing) movements:* Achieved by alternate, coordinated contraction of the medial and lateral pterygoids of opposite sides. |

> [!warning] Diagram Alert
> relations of the lateral pterygoid muscle showing structures emerging from its upper and lower borders and passing between its two heads

#### Relations of the Lateral Pterygoid

As the "key muscle" of the infratemporal region, its relations are highly examinable and crucial for surgical navigation. 

*   **Superficial Relations:**
    *   Masseter muscle.
    *   Ramus of the mandible.
    *   Tendon of the temporalis muscle.
    *   [[Maxillary artery]].
*   **Deep Relations:**
    *   Mandibular nerve.
    *   Middle meningeal artery.
    *   Sphenomandibular ligament.
    *   Deep head of the medial pterygoid muscle.
*   **Structures Emerging at the Upper Border:**
    *   Deep temporal nerves.
    *   Masseteric nerve.
*   **Structures Emerging at the Lower Border:**
    *   Lingual nerve.
    *   Inferior alveolar nerve.
    *   *Note:* The middle meningeal artery and accessory meningeal artery pass upwards deep to the lower border.
*   **Structures Passing through the Gap Between the Two Heads:**
    *   The maxillary artery *enters* the gap to pass into the pterygopalatine fossa.
    *   The buccal branch of the mandibular nerve *comes out* through the gap.
*   **Vascular Network:**
    *   The pterygoid plexus of veins intricately surrounds the lateral pterygoid muscle.

#### Clinical Anatomy

*   **Testing the Muscle:** The lateral pterygoid is clinically tested by asking the patient to open their mouth against resistance. It is the only muscle of mastication that actively depresses the jaw.
*   **Mandibular Nerve Lesion:** The lateral pterygoid facilitates mouth opening by pulling the head of the mandible forward onto the articular tubercle. In a unilateral lesion of the mandibular nerve (V3), the paralyzed side fails to pull forward. The unopposed action of the intact contralateral lateral pterygoid pushes the jaw towards the paralyzed side. As a result, the anterior aspect of the mandible deviates to the side of the lesion when the mouth is opened.
*   **TMJ Dislocation:** Excessive contraction (such as during a wide yawn) can pull the head of the mandible too far anteriorly over the articular tubercle, leading to anterior dislocation of the temporomandibular joint.

#### Mnemonic for Actions of Pterygoids
To avoid confusion between the actions of the medial and lateral pterygoids on jaw elevation/depression, remember:
*   **L**ateral pterygoid **L**owers the jaw.
*   "**La**": Jaw is open, so **La**teral pterygoid opens the mouth.
*   "**Me**": Jaw is closed, so **Me**dial pterygoid closes the mouth.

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
