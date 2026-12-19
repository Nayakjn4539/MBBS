---
status: pending
tags: []
subject: Anatomy
topic: Head And Face
up: 1078
---
# Orbiculais Oculi

### Orbicularis Oculi Muscle

The orbicularis oculi is a prominent sphincter muscle of facial expression situated subcutaneously around the orbital opening and within the eyelids. It plays a critical role in protecting the eye, controlling eyelid movement, and assisting in the drainage of tears. 

#### Anatomical Parts, Attachments, and Actions
The muscle is structurally and functionally divided into three distinct parts: the orbital, palpebral, and lacrimal portions. 

| Part | Origin | Insertion | Action |
| :--- | :--- | :--- | :--- |
| **Orbital Part** | Medial part of the medial palpebral ligament, frontal process of the maxilla, and nasal part of the frontal bone. | Fibers form uninterrupted concentric rings that return to their point of origin. | Forceful and tight closure of the eyelids; protects the eye from bright light, dust, wind, and rain. |
| **Palpebral Part** | Lateral part of the medial palpebral ligament. | Lateral palpebral raphe. | Gentle closure of the eyelids, as seen during involuntary blinking and sleeping. |
| **Lacrimal Part** | Lacrimal fascia and posterior lacrimal crest of the lacrimal bone. | Passes laterally in front of the tarsal plates of both the upper and lower eyelids. | Dilates the lacrimal sac creating a vacuum to suck in lacrimal fluid; directs lacrimal puncta into the lacus lacrimalis; supports the lower lid. |

*Anatomical Note:* The palpebral part of the orbicularis oculi is further subdivided morphologically into *marginal*, *pretarsal*, and *preseptal* parts based on their precise location over the eyelid structures.

#### Nerve Supply
The orbicularis oculi is entirely innervated by the terminal motor branches of the [[facial nerve]] (Cranial Nerve VII):
*   **Temporal branch:** Supplies the upper fibers of the muscle (upper eyelid and superior orbital regions).
*   **Zygomatic branch:** Supplies the lower fibers of the muscle (lower eyelid region).

#### Clinical Anatomy and Applied Significance
*   **Neurological Testing:** The clinical integrity of the orbicularis oculi (and the facial nerve) is tested by asking the patient to shut their eyes as tightly as possible while the examiner attempts to manually pry them open.
*   **Facial Nerve Palsy (e.g., Bell's Palsy):** Damage to the facial nerve leads to unilateral paralysis of the facial muscles. Paralysis of the orbicularis oculi results in:
    *   Inability to completely close the eyelids on the affected side.
    *   **Epiphora:** Overflow of tears onto the cheek, caused by the loss of the lacrimal pump mechanism and the sagging of the lower eyelid.
    *   Risk of exposure keratitis (drying and ulceration of the cornea) due to the lack of blinking and protective closure.
*   **Tissue Planes and the "Black Eye":** The submuscular connective tissue deep to the palpebral part of the orbicularis oculi is loose and continuous with the subaponeurotic space of the scalp. Because of this continuity, effusions of blood from a scalp injury can track downward and pool in the loose tissue of the eyelids, presenting clinically as a bilateral "black eye" (periorbital ecchymosis).

> [!warning] Diagram Alert
> anatomical parts of the orbicularis oculi showing orbital palpebral and lacrimal portions

#### Memory Aid
Here is an easy mnemonic to remember the distinct actions of the three parts of the Orbicularis Oculi:
*   **O**rbital = **O**uch! *(Forceful, tight closure against pain or bright light)*
*   **P**alpebral = **P**eaceful *(Gentle closure for peaceful sleeping and blinking)*
*   **L**acrimal = **L**iquid *(Pumps the liquid/tears into the lacrimal sac)*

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
