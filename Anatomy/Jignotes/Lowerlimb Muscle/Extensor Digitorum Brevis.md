---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 903
---

# Extensor Digitorum Brevis

The **extensor digitorum brevis** is a small, intrinsic muscle situated on the lateral part of the dorsum of the foot. It lies deep to the tendons of the long extensor muscles of the leg. The most medial part of this muscle is anatomically distinct and is specifically referred to as the **extensor hallucis brevis**. 

> [!warning] Diagram Alert
> Illustration showing the dorsum of the foot with the extensor digitorum brevis muscle, its four distinct tendinous slips, and its relationship to the long extensor tendons and dorsalis pedis artery

#### Anatomical Attachments and Innervation

| Feature | Anatomical Description |
| :--- | :--- |
| **Origin** | • Anterior part of the superior (superolateral) surface of the Calcaneum. <br>• Lateral talocalcaneal ligament.<br>• Stem of the inferior extensor retinaculum. |
| **Insertion** | • **Medial slip (Extensor hallucis brevis):** Inserts into the dorsal surface of the base of the proximal phalanx of the great toe.<br>• **Lateral three slips:** Join the lateral sides of the tendons of the [[Extensor digitorum longus]] for the 2nd, 3rd, and 4th toes to form the dorsal digital expansion. |
| **Nerve Supply** | • Lateral terminal branch of the [[Deep peroneal nerve]] (also known as the deep fibular nerve).<br>• **Root value:** L5, S1. |
| **Action** | • Extends the metatarsophalangeal joint of the great toe.<br>• Extends the metatarsophalangeal and interphalangeal joints of the 2nd, 3rd, and 4th toes, particularly when the foot is dorsiflexed. |

#### Key Relations
*   **Superficial:** The muscle belly and its lateral three tendons are covered by the tendons of the extensor digitorum longus and the peroneus tertius.
*   **Vascular and Neural Crossings:** The most medial tendon (extensor hallucis brevis) courses dorsomedially and passes *superficial* to the [[Dorsalis pedis artery]] and the deep peroneal nerve. 
*   **Deep:** The three lateral tendons pass obliquely *deep* to the corresponding tendons of the extensor digitorum longus.

#### Clinical Anatomy
*   **Surgical Landmark:** The muscle belly and the tendon of the extensor hallucis brevis serve as excellent anatomical guides for locating the dorsalis pedis artery and the deep peroneal nerve on the dorsum of the foot.
*   **Lacerations and Injuries:** A laceration of the extensor digitorum brevis leads to very little functional impairment. The long extensor muscles of the leg are powerful enough to compensate for its loss.
*   **Surgical Grafts:** The tendon of the extensor hallucis brevis can be utilized as a local tendon graft in reconstructive surgeries. 
*   **Tarsal Coalition Surgery:** The proximal part of the muscle belly can be mobilized and used as an interposition material to prevent bone fusion after the surgical resection of a calcaneonavicular bar (a common type of tarsal coalition).

***

**Mnemonic for Insertion and Nerve Supply:**
*“**D**eep **P**eroneal serves the **B**revis, one for the **B**ig toe, three for the **R**est.”*
(Reminds you that the **D**eep **P**eroneal nerve supplies the extensor digitorum **B**revis, which sends 1 tendon to the **B**ig toe and 3 to the **R**est of the middle toes).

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
