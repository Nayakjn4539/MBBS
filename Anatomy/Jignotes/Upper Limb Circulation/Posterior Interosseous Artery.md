---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Circulation
up: 338
---

# Posterior Interosseous Artery

The posterior interosseous artery is a vital blood vessel that primarily supplies the posterior compartment of the forearm. It acts as a major source of nourishment for the extensor muscles and participates in the collateral circulation around the [[elbow joint]].

#### Origin and Formation
*   **Parent Vessel:** The posterior interosseous artery arises from the common interosseous artery, which is a short branch of the ulnar artery given off just distal to the radial tuberosity.
*   **Bifurcation:** At the proximal border of the interosseous membrane, the common interosseous artery divides into the anterior interosseous artery and the posterior interosseous artery.

#### Course and Relations
*   **Entry into the Posterior Compartment:** Immediately after its origin, the artery passes backwards through a gap above the proximal border of the interosseous membrane and the oblique cord to enter the back of the forearm.
*   **Descent:** It courses downwards between the superficial and deep layers of the extensor muscles of the forearm.
*   **Neurovascular Bundle:** It is closely accompanied by the [[posterior interosseous nerve]] (the deep branch of the [[radial nerve]]).
*   **Distal Course & Replacement:** As it descends, the artery gradually diminishes in size. About halfway or in the lower fourth of the forearm, it often disappears or is exhausted. At this point, it is reinforced and replaced by the anterior interosseous artery, which pierces the interosseous membrane (at the upper border of the [[pronator quadratus]]) to enter the posterior compartment and supply the distal structures.

> [!warning] Diagram Alert
> anatomical course of the posterior interosseous artery showing its origin from the common interosseous artery and its path across the interosseous membrane into the posterior forearm

#### Branches and Distribution
The posterior interosseous artery gives off several branches to supply the surrounding bones, muscles, and joints:

1.  **Interosseous recurrent artery (or Posterior interosseous recurrent artery):**
    *   **Origin:** Arises from the posterior interosseous artery near its very origin.
    *   **Course:** Ascends between the lateral epicondyle of the [[humerus]] and the olecranon, passing either on or through the supinator muscle and deep to the anconeus muscle. 
    *   **Anastomosis:** It takes part in the anastomoses around the elbow joint by joining the middle collateral artery (the posterior descending branch of the [[profunda brachii artery]]), as well as anastomosing with the posterior ulnar recurrent artery and the superior ulnar collateral artery.
2.  **Muscular branches:** 
    *   Supply the deep and superficial muscles of the back of the forearm (the extensor compartment).

#### Key Anatomical Summary

| Feature | Description |
| :--- | :--- |
| **Origin** | Common interosseous artery (branch of ulnar artery) |
| **Passage** | Gap above the interosseous membrane |
| **Accompanying Nerve** | Posterior interosseous nerve (deep branch of radial nerve) |
| **Major Branch** | Interosseous recurrent artery |
| **Distal Replacement** | Replaced in the lower forearm by the anterior interosseous artery |
| **Primary Target** | Extensor muscles in the posterior compartment of the forearm |

#### Clinical Significance
*   **Collateral Circulation:** The posterior interosseous artery and its recurrent branch are crucial components of the anastomoses around the elbow joint. This arterial network ensures that blood supply to the forearm and hand is maintained even if the [[brachial artery]] is compromised or ligated distal to the origin of the profunda brachii artery.
*   **Compartment Syndrome:** The artery resides within the tightly constrained osteofascial posterior compartment. In cases of trauma or severe swelling, increased pressure can lead to occlusion of the posterior interosseous artery and myoneural ischemia, contributing to a compartment syndrome of the forearm.

***💡 Mnemonic to remember the major neurovascular bundle of the extensor forearm:***
**PIN & PIA** stay close together! 
*   **PIN**: Posterior Interosseous Nerve 
*   **PIA**: Posterior Interosseous Artery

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
