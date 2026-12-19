---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Nerve
up: 860
---

# Patellar Plexus of Nerve

### Patellar Plexus of Nerves

**Location and Extent**
The Patellar Plexus is a superficial network of fine, intertwining nerve fibers located in the anterior region of the knee. It is positioned subcutaneously and lies directly in front of the following structures:
*   The patella
*   The [[ligamentum patellae]] (patellar tendon)
*   The upper end of the tibia

**Formation and Composition**
This neural plexus is formed by the interlacing of four specific cutaneous nerves that descend from the thigh to supply the skin over the knee.

| Contributing Nerve | Specific Branch / Division |
| :--- | :--- |
| **Lateral cutaneous nerve of thigh** | Anterior division |
| **Intermediate cutaneous nerve of thigh** | Main trunk |
| **Medial cutaneous nerve of thigh** | Anterior division |
| **[[Saphenous nerve]]** | Infrapatellar branch |

**Anatomical and Clinical Significance**
*   **Sensory Supply:** It provides sensory innervation to the skin overlying the patella, the anterior aspect of the [[knee joint]], and the proximal anterior leg.
*   **Joint Relations:** The plexus forms part of the immediate anterior relations of the knee joint, sitting just deep to the skin and superficial fascia.
*   **Surgical Vulnerability:** Because these fine nerves lie directly over bony prominences, they are highly susceptible to damage from direct superficial trauma, kneeling injuries, or surgical incisions made during anterior knee procedures (such as total knee arthroplasty or patellar tendon harvesting).

> [!warning] Diagram Alert
> formation and location of the patellar plexus of nerves over the patella and upper tibia

**Mnemonic to Remember the Forming Nerves**
To easily recall the four nerves contributing to the patellar plexus, remember that knee injuries can leave you with a **L I M P**:
*   **L**ateral cutaneous nerve of thigh (anterior division)
*   **I**ntermediate cutaneous nerve of thigh
*   **M**edial cutaneous nerve of thigh (anterior division)
*   **P**atellar branch (Infrapatellar branch of the saphenous nerve)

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
