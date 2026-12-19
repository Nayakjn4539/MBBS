---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Circulation
up: 343
---

# Median Vein of Forearm

The median vein of the forearm is one of the variable superficial veins of the upper limb, primarily responsible for draining deoxygenated blood from the hand and the anterior compartment of the forearm. 

#### Origin and Formation
*   **Origin:** It begins from the palmar venous network (venous plexuses) situated on the palmar surface of the hand.

#### Course and Relations
*   It ascends vertically along the anterior (volar) aspect of the forearm.
*   It travels within the [[superficial fascia]] of the upper limb, communicating with deeper venous channels.

#### Termination and Drainage Patterns
The termination of the median vein of the forearm is highly variable. As it approaches the [[cubital fossa]] (in front of the elbow), it typically displays one of the following anatomical drainage patterns:
1.  **Most Common Pattern:** It ends by draining directly into the [[median cubital vein]] or the [[basilic vein]].
2.  **Bifurcation Variant:** Just distal to the elbow, the vein occasionally divides into two distinct branches:
    *   **Median basilic vein:** Runs proximally and medially to join the basilic vein.
    *   **Median cephalic vein:** Runs proximally and laterally to join the [[cephalic vein]].

> [!warning] Diagram Alert
> superficial veins of the anterior forearm and cubital fossa showing the origin, course, and termination of the median vein of the forearm

#### Summary Table: Anatomical Profile

| Feature | Description |
| :--- | :--- |
| **Classification** | Superficial vein |
| **Origin** | Palmar venous network |
| **Course** | Ascends the anterior aspect of the forearm |
| **Termination** | Median cubital vein, basilic vein, or bifurcates into the cephalic vein and basilic vein |
| **Function** | Drains deoxygenated blood from the palmar surface of the hand and the anterior forearm |

#### Clinical Anatomy
*   **Venipuncture and Intravenous access:** While the median cubital vein, cephalic vein, and basilic vein are the primary vessels of choice for intravenous injections and blood sampling in the cubital fossa, the median vein of the forearm can also be utilized for peripheral venous access. 
*   **Visibility:** Like other superficial veins, it can be made more prominent for clinical procedures by applying a tourniquet around the arm and asking the patient to repeatedly clench and release their fist. This utilizes the muscle pump of the forearm to push blood into the superficial network.

#### Mnemonic
To remember the major superficial veins on the anterior forearm and elbow from lateral to medial, just remember **"C B M"**:
*   **C**ephalic (lateral)
*   **B**asilic (medial)
*   **M**edian vein of the forearm (runs down the middle)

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
