---
status: pending
tags: []
subject: Anatomy
topic: Head And Face
up: 1077
---
# Temple

### Temporal Region (Temple)

The temporal region, commonly known as the temple, is the area situated on the lateral aspect of the head, above the auricle (ear). It encompasses the superficial temporal region (which is conventionally studied with the scalp) and the deeper [[Temporal fossa]]. 

#### Layers of the Superficial Temporal Region
The superficial temporal region overlies the temporal fossa between the superior temporal line and the zygomatic arch. From superficial to deep, it consists of **six layers**:

| Layer | Description |
| :--- | :--- |
| **1. Skin** | Hairy, rich in sebaceous and sweat glands, and firmly adherent to the underlying fascia. |
| **2. Superficial Fascia** | Contains the cutaneous nerves, superficial temporal vessels, and lymphatics. |
| **3. Epicranial Aponeurosis** | A thin extension of the galea aponeurotica which gives origin to the extrinsic muscles of the auricle (auricularis anterior and superior). |
| **4. Temporal Fascia** | A thick aponeurotic sheet that roofs over the temporal fossa. |
| **5. Temporalis Muscle** | A large, fan-shaped muscle of mastication that fills the temporal fossa. |
| **6. Pericranium** | The periosteum firmly adherent to the underlying skull bones. |

#### The Temporal Fossa
The Temporal fossa is the shallow depression on the side of the skull bounded by the temporal lines and the zygomatic arch.

**Boundaries:**
*   **Anterior:** Posterior surfaces of the zygomatic and frontal bones.
*   **Posterior:** Inferior temporal line and supramastoid crest.
*   **Superior:** Superior temporal line.
*   **Inferior:** Zygomatic arch (deep to which the temporal fossa communicates directly with the infratemporal fossa).
*   **Floor (Medial Wall):** Formed by parts of four bones: the frontal, parietal, temporal (squamous part), and the greater wing of the sphenoid.

**Contents of the Temporal Fossa:**
*   Temporalis muscle and its investing fascia.
*   **Deep temporal arteries** (branches of the maxillary artery) and **deep temporal nerves** (branches of the mandibular nerve) supplying the temporalis muscle.
*   **Middle temporal artery** (a branch of the superficial temporal artery).
*   **Zygomaticotemporal nerve** and accompanying artery.

> [!warning] Diagram Alert
> Coronal section of the lateral side of the head demonstrating the temporal fossa, temporalis muscle, and the splitting of the temporal fascia at the zygomatic arch

#### Temporal Fascia
The temporal fascia is a dense, strong aponeurotic sheet that covers the temporalis muscle.
*   **Superior Attachment:** Attached to the superior temporal line. It is single-layered here.
*   **Inferior Attachment:** As it descends toward the zygomatic arch, it **splits into two layers** (superficial and deep) attached to the outer and inner lips of the upper border of the zygomatic arch.
*   **Contents between the split layers:** A small gap containing fat, a branch of the superficial temporal artery, and the zygomaticotemporal nerve.

#### Neurovascular Supply of the Temporal Region

**Arterial Supply:**
*   **Superficial Temporal Artery:** A terminal branch of the external carotid artery. It begins behind the neck of the mandible, crosses the zygomatic root (where its pulsations can be felt), and supplies the superficial tissues.
*   **Deep Temporal Arteries:** Branches of the maxillary artery that supply the temporalis muscle.

**Venous Drainage:**
*   **Superficial Temporal Vein:** Descends in front of the tragus, enters the parotid gland, and joins the maxillary vein to form the retromandibular vein.

**Nerve Supply:**
*   **Sensory:** 
    *   *Auriculotemporal nerve* (branch of the mandibular nerve, V3) supplies the skin of the temporal region.
    *   *Zygomaticotemporal nerve* (branch of the maxillary nerve, V2) supplies the anterior part of the temporal region.
*   **Motor:** 
    *   *Temporal branch of the facial nerve (VII)* supplies the frontal belly of occipitofrontalis and the superior/anterior auricular muscles.
    *   *Deep temporal nerves* (from mandibular nerve, V3) supply the temporalis muscle.

#### Important Landmarks and Clinical Anatomy

**1. The Pterion**
The pterion is a crucial H-shaped sutural junction in the floor of the temporal fossa where four bones meet: **P**arietal, **T**emporal, **S**phenoid, and **F**rontal. 
*   *Mnemonic for bones of the Pterion:* **P**lease **T**ell **S**ome **F**acts (**P**arietal, **T**emporal, **S**phenoid, **F**rontal).
*   **Surface Marking:** It lies approximately 4 cm above the midpoint of the zygomatic arch and 3.5 cm behind the frontozygomatic suture.
*   **Clinical Significance:** The bone is extremely thin here and overlies the anterior division of the Middle meningeal artery. A blow to the side of the head (e.g., in road traffic accidents) can fracture the pterion, causing a rupture of this artery and resulting in a life-threatening Extradural haemorrhage (epidural hematoma). Blood accumulation strips the dura mater from the skull, compressing the underlying motor area of the brain (leading to contralateral hemiplegia). The clot must be evacuated rapidly via a surgical burr hole.

**2. Palpation of the Superficial Temporal Artery**
The superficial temporal artery can be palpated directly anterior to the tragus of the ear, as it crosses the zygomatic root. It is often referred to as the *"anaesthetist's artery"* because its pulse is easily accessible to an anaesthetist positioned at the head of the operating table.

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
