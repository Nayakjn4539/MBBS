---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb
up: 326
---

# Pulp Spaces of Digits

### Structure and Boundaries of the Pulp Space
The pulp space is a specialized, tight fascial compartment located at the palmar aspect of the tips of the fingers and thumb. It is highly adapted to absorb pressure and support the tactile functions of the digits.

*   **Superficial Boundary:** [[Skin]] and [[superficial fascia]].
*   **Deep Boundary:** [[Periosteum]] of the terminal phalanx (distal phalanx).
*   **Internal Architecture:** The space is filled with subcutaneous fat that is firmly partitioned into multiple, small, tight compartments by multiple radiating fibrous septa. These septa extend directly from the deep surface of the skin to the periosteum of the bone. 

> [!warning] Diagram Alert
> Cross-section of a fingertip showing the pulp space, fibrous septa partitioning the subcutaneous fat, and the relationship to the terminal phalanx and its blood vessels

### Vascular Anatomy and its Clinical Relevance
The vascular supply to the terminal phalanx is highly distinct and plays a crucial role in the pathology of digital infections.

| Region of Terminal Phalanx | Proportion | Blood Supply Route | Vulnerability in Pulp Infection |
| :--- | :--- | :--- | :--- |
| **Diaphysis** | Distal four-fifths | Branches travel directly *through* the tight fascial compartments of the pulp space. | Highly vulnerable to compression and subsequent ischemic necrosis. |
| **Epiphysis** | Proximal one-fifth | Branches are given off *proximal* to the pulp space and do not traverse the tight fibrous septa. | Spared (safe from ischemia). |

*Mnemonic:* **E**piphysis **E**scapes (In a pulp space infection, the **E**piphysis is safe from necrosis because its blood supply enters proximally).

### Clinical Anatomy: Whitlow (Felon)
An infection of the pulp space is clinically referred to as a **whitlow** or **felon**. 

*   **Pathogenesis:** Because the fibrous septa create tight, unyielding compartments, any accumulation of pus or inflammatory edema leads to a rapid and severe increase in intra-compartmental pressure. 
*   **Symptoms:** This rising tension presents as severe, throbbing pain at the fingertip.
*   **Complications:** If neglected, the extreme pressure physically occludes the digital arteries passing through the septa. This vascular occlusion leads to **[[avascular necrosis]]** (and subsequent osteomyelitis) of the distal four-fifths of the terminal phalanx. As noted, the proximal one-fifth (the epiphysis) escapes necrosis due to its independent proximal blood supply.
*   **Surgical Treatment:** A whitlow must be treated by surgical drainage. A lateral incision is preferred to effectively break open all the fibrous compartments while avoiding damage to the highly sensitive, tactile tissue located on the volar (palmar) surface of the fingertip.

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
