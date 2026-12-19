---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Ligaments
up: 806
---

# Calcaneofibular Ligament

The **calcaneofibular ligament** is a strong, distinct stabilizing band that forms the middle component of the tripartite lateral collateral ligament complex of the [[Ankle joint]]. It bridges the leg and the hindfoot, playing a vital role in the structural integrity of the lateral ankle. 

#### Anatomical Attachments
*   **Superior Attachment (Origin):** Arises from the notch located on the lower border of the Lateral malleolus of the fibula.
*   **Inferior Attachment (Insertion):** Descends to attach to a small, distinct tubercle on the lateral surface of the [[Calcaneus]].

> [!warning] Diagram Alert
> Lateral view of the ankle joint showing the calcaneofibular ligament extending from the lateral malleolus to the calcaneus with overlying tendons

#### Morphological Features
*   **Shape and Structure:** It is a long, narrow, and rounded cord-like ligament.
*   **Orientation:** It runs obliquely downwards and slightly backwards from the fibula to the calcaneus.
*   **Joint Capsule Relation:** Unlike the anterior and posterior talofibular ligaments, the calcaneofibular ligament is completely *extracapsular*, meaning it is structurally free and separate from the true fibrous capsule of the ankle joint. 

#### Important Relations
| Structure | Relation to Calcaneofibular Ligament |
| :--- | :--- |
| **Superficial** | Crossed superficially by the tendons of the *peroneus longus* and *peroneus brevis* muscles. |
| **Deep** | Separated from the lateral aspect of the ankle joint capsule by a layer of fatty tissue. |

#### Biomechanics and Function
*   Acts as a primary restraint against excessive inversion of the foot.
*   Provides lateral stability to both the talocrural (ankle) joint and the subtalar (talocalcaneal) joint.
*   It becomes maximally taut during dorsiflexion combined with inversion.

#### Clinical Anatomy: Inversion injury
*   **Ankle Sprains:** The lateral ligaments of the ankle are highly susceptible to sprains caused by forceful inversion and plantar flexion of the foot. 
*   **Sequence of Tearing:** In a severe sprain, the anterior talofibular ligament is typically the first to tear. If the deforming force continues, the **calcaneofibular ligament** is the second ligament to rupture.
*   **Clinical Presentation:** Tearing of this ligament results in profound lateral ankle instability, marked swelling, and pain exacerbated by passive inversion of the foot.

#### Mnemonic
To easily remember the three structural bands of the lateral collateral ligament of the ankle, think of the acronym **APC** (like needing an APC pill for ankle pain):
*   **A**nterior talofibular ligament
*   **P**osterior talofibular ligament
*   **C**alcaneofibular ligament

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
