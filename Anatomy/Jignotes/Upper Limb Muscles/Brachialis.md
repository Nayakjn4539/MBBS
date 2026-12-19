---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 382
---

# Brachialis

### Brachialis Muscle

The brachialis is a major muscle of the anterior compartment of the arm. It is a powerful flexor of the forearm and is notable for its deep position and dual innervation.

> [!warning] Diagram Alert
> origin and insertion points of the brachialis muscle on the humerus and ulna

#### Attachments and Function

| Feature | Description |
| :--- | :--- |
| **Origin** | Lower half of the front of the [[humerus]] (including the anteromedial surface and anterolateral surface, and the anterior border). Superiorly, its origin embraces the insertion of the [[deltoid]]. It also arises from the medial and lateral [[intermuscular septa]]. |
| **Insertion** | Tuberosity of the ulna and the rough anterior surface of the coronoid process of the [[ulna]]. |
| **Action** | Powerful flexor of the forearm at the [[elbow joint]]. |

#### Innervation
The brachialis is a **composite muscle** (or hybrid muscle), meaning it receives nerve supply from two distinct peripheral nerves:
*   **Primary Motor Supply:** [[Musculocutaneous nerve]] (C5, C6).
*   **Accessory/Proprioceptive Supply:** A small contribution from the [[radial nerve]] (C7) supplies the lateral part of the muscle. Some sources note this radial nerve supply is primarily proprioceptive.

#### Topographical Relations
*   **Superficial Relations:** The brachialis lies deep to the [[biceps brachii]]. The musculocutaneous nerve runs downward in the fascial septum directly between the biceps brachii and the brachialis. 
*   **Cubital Fossa:** The brachialis forms the floor of the [[cubital fossa]] alongside the [[supinator]]. 
*   **Neurovascular Relations:** In the lower anterior arm, the [[brachial artery]] and [[median nerve]] run superficial to the brachialis. At the elbow, the radial nerve lies on the front of the elbow just lateral to the brachialis, where it divides into its terminal branches within the cubital fossa. 

> [!warning] Diagram Alert
> transverse cross-section of the lower third of the arm showing the deep position of the brachialis relative to the biceps brachii and neurovascular bundles

#### Clinical Anatomy
*   **Nerve Palsy:** In a low radial nerve palsy (such as one occurring in the spiral groove), elbow flexion remains largely intact. This is because the primary motor function for the brachialis is provided by the musculocutaneous nerve, and the brachialis and biceps brachii are the dominant flexors. 

#### Mnemonic for Elbow Flexion
To remember the primary muscles that flex the elbow joint, use the following mnemonic:
*   **Three Bs Bend the elBow:**
    *   ***B*rachialis**
    *   ***B*iceps brachii** (2 heads)
    *   ***B*rachioradialis**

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
