---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Ligaments
up: 808
---

# Posterior Tibiofibular Ligament

The **posterior tibiofibular ligament** is a major stabilizing fibrous band of the lower limb, specifically located at the posterior aspect of the Inferior tibiofibular joint. It plays a critical role in maintaining the structural integrity of the ankle mortise.

#### Anatomical Location and Attachments
*   **Proximal Attachment:** It is attached to the posterior border of the distal (lower) end of the tibia. 
*   **Distal Attachment:** It extends inferolaterally to attach to the posterior surface of the Lateral malleolus of the fibula.
*   **Position:** It spans the posterior aspect of the distal tibiofibular Syndesmosis.

#### Structural Characteristics
*   **Strength:** The posterior tibiofibular ligament is significantly thicker and stronger than its anterior counterpart.
*   **Inferior Transverse Ligament (Deep Part):** 
    *   The distal, deepest portion of the posterior tibiofibular ligament is morphologically distinct and is known as the **inferior transverse tibiofibular ligament**. 
    *   *Attachments:* It forms a thick band that crosses from the proximal end of the lateral malleolar fossa to the posterior border of the tibial articular surface, reaching almost all the way to the medial malleolus.
    *   *Composition:* Unlike many typical ligaments, it has a distinct yellowish color reflecting a high concentration of **yellow elastic fibers**.
    *   *Articulation:* This specialized deep band projects distal to the leg bones and comes into direct contact with the articular surface of the [[Talus]].

> [!warning] Diagram Alert
> posterior view of the ankle joint highlighting the posterior tibiofibular ligament and the deep inferior transverse ligament bridging the tibia and fibula

#### Functional Biomechanics
*   **Mortise Stabilization:** Together with the anterior tibiofibular and interosseous ligaments, it firmly binds the distal ends of the tibia and fibula together, preventing diastasis (separation) of the ankle mortise.
*   **Resistance to Displacement:** The ligament specifically resists the forward movement of the tibia and fibula relative to the talus.
*   **Joint Deepening:** The inferior transverse ligament acts as a posterior "labrum" that deepens the articular socket (mortise) of the ankle joint posteriorly, preventing posterior dislocation of the talus.

#### Clinical Anatomy
*   **High Ankle Sprain (Syndesmotic Sprain):** Injury to the tibiofibular syndesmosis usually involves excessive external rotation or forced dorsiflexion of the foot. Due to its robust strength, the posterior tibiofibular ligament is less frequently completely torn compared to the anterior tibiofibular ligament.
*   **Posterior Malleolus Fracture (Volkmann's Fracture):** Because the posterior tibiofibular ligament is incredibly strong, excessive traumatic force (such as severe twisting injuries of the ankle) will often avulse a bone fragment from the posterior margin of the tibia rather than rupturing the ligament itself.

### Summary Table: Posterior Tibiofibular Ligament

| Feature | Description |
| :--- | :--- |
| **Joint Classification** | Fibrous joint (Syndesmosis) |
| **Origin** | Posterior border of the distal tibia |
| **Insertion** | Posterior aspect of the lateral malleolus (fibula) |
| **Deep Component** | Inferior transverse tibiofibular ligament |
| **Tissue Composition** | Dense regular connective tissue (deep part is rich in yellow elastic fibers) |
| **Primary Function** | Maintains the tibiofibular mortise; resists forward translation of leg bones |

#### Mnemonic for Distal Tibiofibular Syndesmosis Ligaments
To remember the key ligaments binding the distal tibia and fibula, remember the acronym **PAIT**:
*   **P**osterior tibiofibular ligament (Strongest, posterior)
*   **A**nterior tibiofibular ligament (Anterior)
*   **I**nterosseous tibiofibular ligament (Deepest, strongest bond between the shafts)
*   **T**ransverse (Inferior) tibiofibular ligament (Deepest part of the posterior ligament)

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
