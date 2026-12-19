---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Ligaments
up: 805
---

# Anterior Talofibular Ligament

### Anterior Talofibular Ligament (ATFL)

The **Anterior Talofibular Ligament (ATFL)** is a short, flat band of dense connective tissue that forms a crucial anatomical component of the lateral collateral ligament complex of the [[ankle joint]]. It is the weakest of the lateral ligaments but serves as a primary static stabilizer of the lateral ankle. 

#### Anatomical Attachments
The ATFL courses obliquely across the anterolateral aspect of the ankle. 

| Feature | Anatomical Description |
| :--- | :--- |
| **Origin** | Arises from the anterior margin and surface of the lateral malleolus of the fibula. |
| **Insertion** | Extends anteromedially to attach to the [[talus]], specifically inserting anterior to the lateral articular facet and onto the lateral aspect of the talar neck. |
| **Direction of Fibers** | Anteromedial and horizontal (when the foot is in a neutral plantigrade position). |

#### Functional Biomechanics
*   **Primary Restraint:** The ATFL acts as the primary restraint to inversion of the foot in plantar flexion.
*   **Translational Control:** It restricts anterior displacement (forward translation) of the talus relative to the tibia and fibula within the talocrural mortise.
*   **Positional Tension:** The ligament is most relaxed in dorsiflexion and becomes maximally taut when the foot is plantar-flexed. 

#### Clinical Anatomy: Ankle Sprains
*   **Mechanism of Injury:** Acute lateral ankle sprains almost always occur when the foot undergoes forceful **plantar flexion and excessive inversion**. 
*   **Most Vulnerable Ligament:** Because it is taut during plantar flexion, the ATFL is the *most commonly injured* ligament in the entire body. 
*   **Clinical Presentation:** Tearing of the ATFL gives rise to severe localized pain, ecchymosis, and swelling directly over the anterolateral aspect of the ankle. 
*   **Anterior Drawer Test:** Clinicians test the integrity of the ATFL by pulling the heel forward on a stabilized tibia (Anterior Drawer Test). Excessive anterior translation indicates an ATFL rupture.

> **Mnemonic for lateral ankle ligament injuries:**
> **A**lways **T**orn **F**irst **L**igament = **A**nterior **T**alofibular **L**igament.

> [!warning] Diagram Alert
> lateral view of the ankle joint showing the fibula, talus, calcaneus, and the three bands of the lateral collateral ligament with emphasis on the anterior talofibular ligament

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
