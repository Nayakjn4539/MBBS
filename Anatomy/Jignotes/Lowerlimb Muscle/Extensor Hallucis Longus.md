---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 900
---

# Extensor Hallucis Longus

The **extensor hallucis longus** is a thin skeletal muscle located in the anterior compartment of the leg. It is situated between the tibialis anterior and the extensor digitorum longus muscles. 

#### Muscle Attachments, Nerve Supply, and Action

| Feature | Description |
| :--- | :--- |
| **Origin** | Middle half of the medial surface of the shaft of the fibula (posterior to the origin of extensor digitorum longus) and the adjoining interosseous membrane. |
| **Insertion** | Dorsal surface of the base of the distal phalanx of the great toe (hallux). It also sends a thin prolongation to the dorsal surface of the metatarsophalangeal joint and an expansion to the base of the proximal phalanx. |
| **Nerve Supply** | [[Deep peroneal nerve]] (L5, S1). |
| **Action** | Extends the great toe (at the metatarsophalangeal and interphalangeal joints) and assists in **dorsiflexion** of the foot at the ankle joint. |

#### Course and Relations
*   **In the Leg:** The muscle lies deep between, and is partially overlapped by, the *tibialis anterior* medially and the *extensor digitorum longus* laterally.
*   **At the Ankle:** The tendon forms on the anterior border of the muscle. It descends and passes deep to the superior extensor retinaculum and through the inferior extensor retinaculum.
*   **Neurovascular Relations:** In the upper part of the leg, the anterior tibial vessels and deep peroneal nerve lie between the extensor digitorum longus and tibialis anterior. Near the ankle, the extensor hallucis longus tendon crosses *anterior* to the [[anterior tibial artery]] from lateral to medial to lie on the vessel's medial side.

> [!warning] Diagram Alert
> Anterior compartment of the leg showing the origin, course, and insertion of the extensor hallucis longus muscle along with its relation to the anterior tibial vessels and deep peroneal nerve

#### Blood Supply
*   **Arterial Supply:** Primarily supplied by muscular branches of the **anterior tibial artery**.

#### Clinical Anatomy
*   **Muscle Testing:** The muscle is tested by asking the patient to extend the great toe against resistance provided by the physician's hand. The tendon can be easily seen and palpated on the dorsum of the foot during this action.
*   **Tendon Reflex:** A clinical tap on the tendon of the extensor hallucis longus can sometimes be used to evaluate the integrity of the **L5 spinal segment**.
*   **Nerve Injury:** Damage to the deep peroneal nerve (e.g., at the fibular neck) paralyzes the extensor hallucis longus along with other anterior compartment muscles, resulting in an inability to extend the big toe and a clinical condition known as **foot drop** (loss of dorsiflexion).

#### Mnemonic for Anterior Ankle Structures
To remember the arrangement of structures passing deep to the extensor retinaculum at the ankle from medial to lateral:
***T*all *H*imalayas *A*re *N*ever *D*ry *P*laces**
*   **T** = Tibialis anterior
*   **H** = Extensor **Hallucis** longus
*   **A** = Anterior tibial Artery
*   **N** = Deep peroneal Nerve
*   **D** = Extensor Digitorum longus
*   **P** = Peroneus tertius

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
