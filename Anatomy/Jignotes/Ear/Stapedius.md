---
status: pending
tags: []
subject: Anatomy
topic: Ear
up: 1188
---
# Stapedius

### Stapedius Muscle

The stapedius is the smallest skeletal muscle in the human body. It is located within the tympanic cavity (middle ear) and plays a crucial protective role in the auditory system. 

#### Embryological Derivation
*   The stapedius muscle develops from the mesoderm of the **second pharyngeal arch**.

#### Location and Attachments
*   **Location:** The muscle belly lies entirely hidden within a small conical bony projection called the **pyramidal eminence**, which is located on the posterior wall of the middle ear cavity. 
*   **Origin:** It arises from the internal walls of the bony canal within the pyramidal eminence.
*   **Insertion:** The delicate tendon of the stapedius emerges through a pinpoint opening at the apex of the pyramid and passes forwards to insert into the **posterior surface of the neck of the stapes**.

> [!warning] Diagram Alert
> schematic lateral view of the posterior wall of the middle ear showing the pyramidal eminence, stapedius tendon inserting into the stapes, and the facial nerve canal

#### Innervation and Vascular Supply
*   **Nerve Supply:** It is supplied by the **nerve to stapedius**, which is a branch of the **[[facial nerve]]** (Cranial Nerve VII). This branch arises from the vertical (mastoid) segment of the facial canal, exactly opposite to the pyramid of the middle ear.

#### Action and Physiology
*   **Acoustic Reflex:** The primary function of the stapedius is to contract reflexively in response to loud, high-pitched sounds.
*   **Mechanism:** By pulling the neck of the stapes posteriorly, it tilts the footplate of the stapes and tightens the anular ligament. This action restricts the movement of the stapes against the oval window, effectively **dampening excessive vibrations** before they can reach and damage the delicate structures of the internal ear. 

#### Muscle Profile Summary

| Feature | Description |
| :--- | :--- |
| **Origin** | Walls of the bony canal within the pyramidal eminence |
| **Insertion** | Posterior surface of the neck of the stapes |
| **Nerve Supply** | Nerve to stapedius (branch of Facial nerve, CN VII) |
| **Action** | Dampens excessive vibrations of the stapes to loud sounds |
| **Derivation** | Second pharyngeal arch |

#### Clinical Anatomy

*   **Hyperacusis:** If the stapedius muscle is paralyzed, its dampening effect is lost. As a result, the movements of the stapes are uninhibited, and ordinary sounds are transmitted to the inner ear with excessive force. This causes normal sounds to be perceived as uncomfortably loud, distorted, and painful—a condition known as hyperacusis. 
*   **Facial Nerve Lesions (Bell's Palsy):** Because the nerve to stapedius branches off the facial nerve within the facial canal, a lesion of the facial nerve *proximal* (above) to the origin of the nerve to stapedius will cause hyperacusis along with facial muscle paralysis. Conversely, a lesion *distal* to this branch (e.g., at the stylomastoid foramen) will cause facial paralysis but will spare the stapedius, meaning hearing remains normal.

#### Mnemonic
To easily remember the key facts about the stapedius, use the **Rule of S**:
*   **S**tapedius muscle
*   **S**mallest muscle in the body
*   **S**tapes (Insertion)
*   **S**eventh cranial nerve (Nerve supply)
*   **S**econd pharyngeal arch (Embryology)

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
