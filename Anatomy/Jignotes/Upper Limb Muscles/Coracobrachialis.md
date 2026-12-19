---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 383
---

# Coracobrachialis

### Coracobrachialis Muscle

The coracobrachialis is an elongated muscle located in the anterior compartment of the arm (the flexor compartment). Morphologically and clinically, it serves as a critical landmark for various neurovascular structures within the upper limb.

#### Origin, Insertion, Innervation, and Action

| Feature | Description |
| :--- | :--- |
| **Origin** | Arises from the apex of the coracoid process of the [[scapula]] (it shares this common tendinous origin with the short head of the [[biceps brachii]]). |
| **Insertion** | Inserts into a linear roughening on the middle one-third of the medial border and surface of the shaft of the [[humerus]]. |
| **Nerve Supply** | Innervated by the [[musculocutaneous nerve]] (roots C5, C6, and C7). |
| **Action** | Acts as a flexor of the arm at the glenohumeral joint (shoulder joint) and functions as an accessory adductor of the arm. |

> [!warning] Diagram Alert
> Anterior view of the arm demonstrating the attachments of the coracobrachialis and its piercing by the musculocutaneous nerve

#### Topographical Relations
The coracobrachialis lies on the medial side of the short head of the biceps brachii. Together with the short head of the biceps brachii and the upper part of the shaft of the humerus, it forms the narrow lateral wall of the [[axilla]]. 
The most defining anatomical relationship of this muscle is that it is directly pierced by the musculocutaneous nerve shortly after the nerve arises from the lateral cord of the brachial plexus.

#### Morphological and Evolutionary Importance
The coracobrachialis is an evolutionarily significant muscle:
*   **Homology:** It morphologically represents the medial compartment of the arm, making it homologous to the well-developed adductor compartment of the thigh.
*   **Tricipital Origins:** In certain animals, the muscle has three distinct heads (tricipital). In humans, the upper two heads are fused into a single belly, and the musculocutaneous nerve passes *between* these fused heads to pierce the muscle. 
*   **The Third Head:** The lowest (third) head has generally disappeared in humans. However, its persistence is clinically relevant. When it persists, it manifests as the ligament of Struthers, a fibrous band extending from a trochlear spine to the medial epicondyle of the humerus. The [[pronator teres]] can take partial origin from this ligament, and crucially, the [[median nerve]] and the [[brachial artery]] may pass beneath it, creating a potential site for neurovascular entrapment.

#### Anatomical Events at the Level of Coracobrachialis Insertion
The insertion of the coracobrachialis at the mid-shaft of the humerus marks a major anatomical transition zone in the arm. Multiple structural changes occur exactly at this horizontal level:

1.  **Bone and Fascia:**
    *   The circular shaft of the humerus becomes triangular below this level.
    *   The medial intermuscular septum and [[lateral intermuscular septum]] become distinctly well-defined.
2.  **Muscles:**
    *   The [[deltoid]] muscle is inserted laterally at this exact level.
    *   This level marks the upper limit of the origins for the [[brachialis]] muscle and the medial head of the [[triceps brachii]].
3.  **Arteries:**
    *   The brachial artery crosses from the medial side of the arm to its anterior aspect.
    *   The [[profunda brachii artery]] enters the spiral groove and divides into its terminal branches.
    *   The superior ulnar collateral artery branches off from the brachial artery.
    *   The nutrient artery of the humerus enters the bone.
4.  **Veins and Nerves:**
    *   The [[basilic vein]] pierces the deep fascia to join the deep veins.
    *   The median nerve crosses anterior to the brachial artery from the lateral to the medial side.
    *   The [[ulnar nerve]] pierces the medial intermuscular septum to enter the posterior compartment.
    *   The [[radial nerve]] pierces the lateral intermuscular septum to pass into the anterior compartment.
    *   The medial cutaneous nerve of the arm and the medial cutaneous nerve of the forearm both pierce the deep fascia to become superficial.

> **Mnemonic for events at the insertion of Coracobrachialis:**
> To remember the crossing of the major nerves at this exact mid-arm level, use the mnemonic **"MUR"**:
> *   **M**edian nerve moves **M**edially (crosses the artery).
> *   **U**lnar nerve goes **U**nder (pierces septum to go posterior).
> *   **R**adial nerve comes **R**ound (pierces septum to go anterior).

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
