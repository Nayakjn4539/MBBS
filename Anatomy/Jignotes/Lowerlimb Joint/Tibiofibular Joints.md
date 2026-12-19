---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Joint
up: 926
---

# Tibiofibular Joints

The tibia and fibula articulate with each other at three distinct levels along the leg, forming the superior, middle, and inferior tibiofibular joints. These joints work sequentially to provide structural stability to the leg and flexibility to the ankle.

> [!warning] Diagram Alert
> Anterior and posterior views of the tibia and fibula highlighting the superior, middle, and inferior tibiofibular joints along with their associated ligaments

### Superior Tibiofibular Joint
*   **Type of Joint:** It is a plane synovial joint.
*   **Articular Surfaces:** The joint is formed by the articulation between the circular articular facet on the superior surface of the fibular head and the corresponding articular facet on the posterolateral aspect of the lateral condyle of the tibia.
*   **Important Relations:** The tendon of the popliteus muscle courses closely across the posterior surface of this joint.

### Middle Tibiofibular Joint
*   **Type of Joint:** It is classified as a syndesmosis.
*   **Connecting Structure:** The joint is formed by the tough interosseous membrane that securely attaches to the interosseous borders of both the tibia and the fibula.
*   **Functions:** 
    1.  Keeps the tibia and fibula at an optimal distance from each other.
    2.  Increases the available surface area for the attachment of deep muscles of the leg.
    3.  Helps in transmitting forces and weight between the two bones.

### Inferior Tibiofibular Joint
*   **Type of Joint:** It is a syndesmosis, which is a fibrous joint formed entirely by ligaments.
*   **Articular Surfaces:** Formed between the triangular rough area situated above the medial surface of the lateral malleolus of the fibula and the corresponding fibular notch on the lower end of the tibia.
*   **Ligaments:** This joint is held together by four major ligaments:
    *   *Anterior tibiofibular ligament:* Reinforces the joint anteriorly.
    *   *Posterior tibiofibular ligament:* Reinforces the joint posteriorly.
    *   *Inferior transverse tibiofibular ligament:* A specialized band located posteroinferiorly.
    *   *Interosseous tibiofibular ligament:* A very thick and strong ligament located centrally, acting as the primary bond of the joint.

> **Mnemonic for Inferior Tibiofibular Joint Ligaments:**
> **PAII** (Think of the ligaments holding the bones together like a structurally sound "PIE")
> **P**osterior tibiofibular ligament
> **A**nterior tibiofibular ligament
> **I**nferior transverse tibiofibular ligament
> **I**nterosseous tibiofibular ligament

### Nerve Supply and Movements
*   **Nerve Supply:** The tibiofibular joints are innervated by the deep peroneal (fibular), tibial, and saphenous nerves.
*   **Movements:** While these joints are firmly bound to ensure stability, they permit slight gliding movements. Most notably, the lateral malleolus rotates laterally and moves slightly upward during dorsiflexion of the ankle. 

### Clinical Anatomy
*   **Ankle Stability:** The inferior tibiofibular joint is exceptionally strong. The integrity of its uniting ligaments is one of the most important factors in maintaining the stable tibiofibular mortise (socket) of the ankle joint.
*   **Joint Suppleness:** The slight lateral rotational movement of the lateral malleolus at the inferior joint is clinically vital. It provides necessary suppleness to the ankle, allowing the wider anterior portion of the talus to slide seamlessly into the bony mortise during full dorsiflexion without causing fractures.

### Summary of Tibiofibular Joints

| Joint | Type | Key Structures / Ligaments | Primary Function |
| :--- | :--- | :--- | :--- |
| **Superior** | Plane synovial | Facets on lateral tibial condyle and fibular head | Allows minor gliding to accommodate ankle movement |
| **Middle** | Syndesmosis | Interosseous membrane | Binds shafts, provides muscle attachment, transmits forces |
| **Inferior** | Syndesmosis | Anterior, Posterior, Inferior transverse, and Interosseous tibiofibular ligaments | Stabilizes the ankle mortise while allowing slight lateral expansion |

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
