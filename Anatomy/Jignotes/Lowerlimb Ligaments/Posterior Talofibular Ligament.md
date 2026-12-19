---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Ligaments
up: 807
---

# Posterior Talofibular Ligament

### Posterior Talofibular Ligament (PTFL)

The **posterior talofibular ligament (PTFL)** is a robust and thick band of connective tissue that constitutes the posterior component of the lateral collateral ligament complex of the [[ankle joint]]. 

#### Anatomical Attachments
*   **Proximal (Fibular) Attachment:** It originates from the lower part of the malleolar fossa, which is located on the medial and posterior aspect of the lateral malleolus of the fibula.
*   **Distal (Talar) Attachment:** The ligament passes horizontally backwards to insert onto the lateral tubercle of the posterior process (posterolateral tubercle) of the [[talus]].
*   **Extension of Attachment:** The talar insertion extends superiorly into the distinct groove or depression situated between the lateral tubercle and the posterior border of the talar trochlear surface.

> [!warning] Diagram Alert
> posterior view of the ankle joint highlighting the lateral collateral ligament complex and the posterior talofibular ligament attaching to the talus

#### Functional Anatomy & Biomechanics
*   **Primary Role:** The PTFL acts as a primary stabilizer of the posterior aspect of the ankle mortise.
*   **Resistance to Displacement:** Along with the calcaneofibular and posterior tibiotalar ligaments, its posterior trajectory allows it to firmly resist the forward movement (anterior translation) of the tibia and fibula over the talus.
*   **Positional Tension:** The ligament is relatively relaxed during plantar flexion but becomes maximally taut in extreme dorsiflexion, helping to lock the talus securely within the mortise.

#### Table: Summary of the Lateral Ligaments of the Ankle
| Ligament | Proximal Attachment | Distal Attachment | Clinical Note |
| :--- | :--- | :--- | :--- |
| **Anterior Talofibular (ATFL)** | Anterior margin of lateral malleolus | Neck of the talus | Weakest; most commonly injured in plantar-flexion/inversion sprains |
| **Calcaneofibular (CFL)** | Notch on the lower border of lateral malleolus | Lateral surface of the calcaneum | Second most commonly injured; crosses the subtalar joint |
| **Posterior Talofibular (PTFL)** | Malleolar fossa of lateral malleolus | Posterior process of the talus | Strongest; rarely torn in isolation |

*Note: The ATFL, CFL, and PTFL collectively comprise the lateral ligaments of the ankle joint and provide multi-planar stability to the lateral ankle.*

#### Clinical Significance
*   **Inversion Sprains:** Lateral ankle sprains (inversion injuries) are among the most common musculoskeletal injuries. However, because the PTFL is extremely strong and thick, it is the *least* likely of the lateral ligament complex to tear. Severe trauma, such as a complete dislocation of the ankle, is usually required to rupture the PTFL.
*   **Avulsion Injuries:** Because of the ligament's high tensile strength, severe stress applied to the PTFL may lead to an avulsion fracture of the lateral tubercle of the posterior process of the talus or the lateral malleolus, rather than a mid-substance tear of the ligament itself.

#### Mnemonic for Lateral Ankle Ligaments Injury Frequency
**A**lways **T**ear **F**irst, **C**an't **T**ear **P**osteriorly!
*   **A**lways **T**ear **F**irst = **A**nterior **T**alofibular Ligament (weakest, most commonly torn)
*   **C**an't = **C**alcaneofibular Ligament (second most commonly torn)
*   **T**ear **P**osteriorly = **P**osterior **T**alofibular Ligament (strongest, rarely torn)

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
