---
status: pending
tags: []
subject: Anatomy
topic: Temporal Region
up: 1148
---
# Temporalis

### Temporalis Muscle

The temporalis is a large, fan-shaped muscle situated on the lateral aspect of the skull. It is one of the four primary muscles of mastication derived from the mesoderm of the first branchial arch. 

> [!warning] Diagram Alert
> lateral view of the skull showing the origin and insertion of the temporalis muscle

#### Attachments
*   **Origin:** The muscle arises from the floor of the [[temporal fossa]] and from the deep surface of the overlying temporal fascia. 
*   **Insertion:** The muscle fibers converge inferiorly to form a strong tendon that passes deep to the zygomatic arch. It inserts into the medial surface, apex, and anterior border of the coronoid process, with fibers continuing down the anterior border of the ramus of the mandible.

#### Nerve and Blood Supply
*   **Nerve Supply:** The temporalis is innervated by the deep temporal nerves, which are branches of the anterior division of the mandibular nerve (V3).
*   **Blood Supply:** The arterial supply is derived primarily from the anterior and posterior deep temporal arteries (branches of the second part of the [[maxillary artery]]) and the middle temporal artery (a branch of the superficial temporal artery).

#### Actions
The temporalis muscle is a powerful muscle that performs two primary movements at the temporomandibular joint:
1.  **Elevation:** The anterior and superior fibers are vertically oriented and contract to elevate the mandible, closing the mouth forcefully to bite and chew food.
2.  **Retraction:** The posterior fibers are oriented almost horizontally. When they contract, they pull the mandible backward, retracting it after it has been protruded. 

#### Fascial Coverings and Relations
*   **Temporal Fascia:** The temporalis is roofed over by the temporal fascia, a thick aponeurotic sheet attached superiorly to the superior temporal line. Inferiorly, it splits into two layers that attach to the inner and outer lips of the upper border of the zygomatic arch.
*   **Deep Relations:** The deep surface of the temporal fascia gives origin to some of the superficial fibers of the temporalis muscle itself. The masseteric nerve passes laterally through the mandibular notch in close relation to the insertion of the temporalis.

#### Summary of the Temporalis Muscle

| Feature | Description |
| :--- | :--- |
| **Shape** | Fan-shaped or bipennate muscle filling the temporal region |
| **Origin** | Floor of the temporal fossa and deep surface of temporal fascia |
| **Insertion** | Coronoid process and the anterior border of the mandibular ramus |
| **Nerve Supply** | Deep temporal branches of the mandibular nerve (V3) |
| **Action** | Elevates the mandible (closes jaw); posterior fibers retract the mandible |

#### Mnemonics

To remember the innervation of the muscles derived from the 1st branchial arch (which includes the Temporalis), use the mnemonic **M.D. My TV**:
*   **M**astication muscles (**M**asseter, **T**emporalis, lateral and medial **P**terygoids)
*   **D**igastric (anterior belly)
*   **My**lohyoid
*   **T**ensor **T**ympani
*   **T**ensor **V**eli palatini 

To remember the specific actions of the Temporalis muscle:
*   **T**emporalis **E**ats **R**ibeye (**T**emporalis = **E**levates + **R**etracts).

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
