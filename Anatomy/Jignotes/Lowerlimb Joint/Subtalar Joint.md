---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Joint
up: 928
---
# Subtalar Joint

### Definition and Classification
The **subtalar joint** (also known as the *talocalcanean joint*) is a complex articulation of the hindfoot. Clinically and functionally, it is considered a single unit that facilitates adjusting the foot to uneven ground, but anatomically it is separated into distinct compartments.
*   **Anatomical Subtalar Joint**: Refers strictly to the posterior articulation between the [[Talus]] and the Calcaneum.
*   **Clinical Subtalar Joint**: Often includes the anterior, medial, and posterior articulations (incorporating the *talocalcaneonavicular joint*), acting as a single functional unit.
*   **Joint Type**: Modified multiaxial synovial joint (plane gliding variety).

> [!warning] Diagram Alert
> Articular surfaces and ligaments of the subtalar joint showing the talus, calcaneum, and sinus tarsi

### Articular Surfaces
The articulation occurs between the inferior surface of the talus and the superior surface of the calcaneum. The joint is distinctly divided by a structural anatomical gap.
1.  **Posterior Articulation (Talocalcanean joint proper)**: The *concave* undersurface of the body of the talus articulates with the *convex* posterior facet of the calcaneum.
2.  **Anterior and Medial Articulations**: Form part of the *talocalcaneonavicular joint*. The convex inferior surface of the head of the talus articulates with the concave anterior and middle facets of the calcaneum.
3.  **Sinus tarsi (Tarsal Canal)**: A conical hollow and tunnel-like space separating the posterior articulation from the anterior and medial articulations. 

### Ligaments
The joint is reinforced by a fibrous capsule and several strong ligaments that serve as the primary stabilizers of the hindfoot.
*   **Fibrous Capsule**: Surrounds the posterior joint, attaching close to the articular margins. It is relatively thin and loose but thickened in areas by the associated ligaments.
*   **Interosseous talocalcanean ligament**: The principal bond of union between the talus and calcaneum. It is a very thick, strong band located deep within the sinus tarsi.
*   **Cervical Ligament**: Positioned just lateral to the interosseous ligament within the sinus tarsi, providing additional structural stability.
*   **Lateral Talocalcanean Ligament**: A short band lying deep to the calcaneofibular ligament, connecting the lateral processes of the talus and calcaneum.
*   **Medial Talocalcanean Ligament**: Connects the medial tubercle of the talus to the posterior aspect of the sustentaculum tali.

### Movements and Mechanics
The unique orientation of the subtalar joint allows the foot to adapt to uneven terrain. The primary movements permitted at the subtalar joint (in conjunction with the transverse tarsal joints) are **inversion** and **eversion**.

*   **Inversion**: The medial border of the foot is elevated, and the sole faces medially.
*   **Eversion**: The lateral border of the foot is elevated, and the sole faces laterally.

| Movement | Definition | Principal Muscles Involved | Accessory Muscles |
| :--- | :--- | :--- | :--- |
| **Inversion** | Turning the sole of the foot inward | Tibialis posterior, Tibialis anterior | Flexor hallucis longus, Flexor digitorum longus |
| **Eversion** | Turning the sole of the foot outward | Peroneus longus, Peroneus brevis | Peroneus tertius |

> **Mnemonic for Subtalar Joint Movements:**
> **T**ibialis turns **T**oward the midline (Inversion)
> **P**eroneus **P**oints **P**ast the midline (Eversion)

### Clinical Anatomy
*   **Ankle Sprains**: True sprains of the ankle joint itself are often caused by forced plantar flexion, but so-called "abduction sprains" are almost always injuries to the ligaments of the subtalar joint during excessive inversion or eversion.
*   **Tarsal Coalition**: A hereditary condition where there is an abnormal fibrous, cartilaginous, or osseous union between the tarsal bones (often talocalcaneal coalition). This restricts subtalar movement, leading to a rigid, painful flat foot (peroneal spastic flat foot) and recurrent sprains.
*   **Subtalar Dislocation**: Due to the immense strength of the interosseous talocalcanean ligament, isolated subtalar dislocation is rare and usually occurs only with high-impact trauma involving forced inversion or eversion, frequently accompanied by fractures of the malleoli or talus.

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
