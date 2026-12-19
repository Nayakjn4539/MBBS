---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Bone
up: 796
---
# Fibula

### General Features
The fibula is the lateral and smaller bone of the leg. It is homologous with the ulna of the upper limb. Unlike the tibia, it does not bear weight directly and does not participate in the formation of the knee joint. Its primary functions are to provide widespread muscle attachments and to act as a stabilizing strut for the ankle joint. 

### Side Determination
To determine the side of the fibula, hold the bone vertically and observe the following features:
1. **Upper End (Head):** Slightly expanded and rounded in all directions.
2. **Lower End (Lateral malleolus):** Expanded anteroposteriorly and flattened from side to side. 
3. **Malleolar Fossa:** On the medial aspect of the lower end, there is a smooth, triangular articular facet anteriorly and a deep depression called the malleolar fossa posteriorly. 

*Anatomical Position:* Hold the bone vertically in the corresponding hand, ensuring the lateral malleolus projects downwards and laterally, while the malleolar fossa faces posteriorly.

> [!warning] Diagram Alert
> right fibula anterior and posterior views showing muscle attachments and bony landmarks

### Gross Anatomy and Features
The fibula is divided into three main parts: an upper end, a shaft, and a lower end.

#### 1. Upper End (Head)
*   Slightly expanded in all directions.
*   **Superior surface:** Bears a circular articular facet that articulates with the lateral condyle of the tibia to form the superior tibiofibular joint.
*   **Styloid Process (Apex):** A blunt, upward projection located on the posterolateral aspect of the head.

#### 2. Shaft
The shaft is long, slender, and distinctly molded by the muscles attached to it. It exhibits three borders and three surfaces:
*   **Borders:**
    *   *Anterior border:* Begins just below the head and divides into two ridges at the lower end, enclosing a subcutaneous triangular area.
    *   *Posterior border:* Rounded and prominent.
    *   *Medial (Interosseous) border:* Lies medial to the anterior border and gives attachment to the interosseous membrane.
*   **Surfaces:**
    *   *Medial surface:* Located between the anterior and interosseous borders.
    *   *Lateral surface:* Located between the anterior and posterior borders.
    *   *Posterior surface:* Located between the interosseous and posterior borders. It is the largest surface and is divided by a vertical ridge called the medial crest.

#### 3. Lower End (Lateral Malleolus)
*   Prolonged downwards to form the lateral malleolus.
*   Its tip extends about 0.5 cm lower than the medial malleolus of the tibia.
*   **Medial surface:** Bears a triangular articular facet for the talus.
*   **Posterior surface:** Marked by a groove for the peroneal tendons.

### Muscle and Ligamentous Attachments

| Part of Bone | Muscular Attachments | Ligamentous & Other Attachments |
| :--- | :--- | :--- |
| **Head / Styloid Process** | Insertion of **Biceps femoris** (embraces the collateral ligament). | Fibular collateral ligament of the knee joint. |
| **Medial Surface** | Origin of **Extensor digitorum longus**, **Extensor hallucis longus**, and **Peroneus tertius**. | Interosseous membrane (along the interosseous border). |
| **Lateral Surface** | Origin of **Peroneus longus** (upper part) and **Peroneus brevis** (lower part). | - |
| **Posterior Surface** | Origin of **Soleus** (upper 1/4th), **Flexor hallucis longus** (lower 3/4th), and **Tibialis posterior**. | - |
| **Lateral Malleolus** | - | Anterior and posterior talofibular ligaments, calcaneofibular ligament. |

> **Mnemonic for the Lateral Compartment of the Leg (Fibula's Lateral Surface):**
> **P**eanut **B**utter!
> **P**eroneus longus, **B**revis (Both supplied by the superficial peroneal nerve).

### Articulations
The fibula forms three joints with adjacent bones:
1. **Superior tibiofibular joint:** Plane synovial joint between the head of the fibula and the lateral condyle of the tibia.
2. **Middle tibiofibular joint:** Formed by the interosseous membrane connecting the shafts of the tibia and fibula.
3. **Inferior tibiofibular joint:** A strong fibrous joint (Syndesmosis) between the lower ends of the tibia and fibula.
4. **Ankle joint:** The lateral malleolus articulates with the lateral surface of the talus.

### Ossification and The "Exception" to the Law
The fibula ossifies from **one primary center** (for the shaft) and **two secondary centers** (one for each end).
*   **Primary Center:** Appears in the shaft during the 8th week of intrauterine life.
*   **Secondary Centers:** 
    *   Lower end appears during the 1st year.
    *   Upper end appears during the 4th year.
*   **The Exception:** According to the general law of ossification, the secondary center that appears first should fuse last. However, the fibula **violates this law**. The secondary center for the lower end appears *first* (because it is a pressure epiphysis) but also fuses *first* (around 18 years). The upper end appears *last* but fuses *last* (around 20 years) because it is the growing end of the bone.

### Clinical Anatomy
*   **Neck Fractures and Nerve Injury:** The [[Common peroneal nerve]] wraps around the posterolateral aspect of the neck of the fibula. A fracture here, or a tight plaster cast, can compress or sever the nerve. This denervates the anterior and lateral compartment muscles of the leg, resulting in Foot drop (inability to dorsiflex the foot) and loss of eversion.
*   **Bone Grafting:** Because the fibula is not a direct weight-bearing bone, a segment of its shaft can be safely harvested to repair bone defects elsewhere in the body (e.g., mandibular reconstruction). The bone's nutrient artery is often preserved as a vascularized Bone graft.
*   **Pott's Fracture:** A fracture-dislocation of the ankle often involves the lateral malleolus. As the lateral malleolus provides critical stability to the ankle joint mortise, forced eversion/inversion injuries frequently fracture the lower end of the fibula.

---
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
