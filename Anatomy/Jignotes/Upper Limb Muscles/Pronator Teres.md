---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 387
---

# Pronator Teres

### Overview
The pronator teres is a prominent superficial muscle located in the anterior compartment of the forearm. It serves as a primary pronator of the upper limb and acts as an essential structural landmark in the [[cubital fossa]] region. Unlike several other anterior forearm muscles, the tendon of the pronator teres does not cross the [[flexor retinaculum]] of the wrist. 

> [!warning] Diagram Alert
> Anatomical diagram of the cubital fossa showing the medial boundary formed by the pronator teres, and the median nerve passing between its two heads

### Origin and Insertion
The muscle is composed of two distinct heads of origin that merge to attach onto the lateral radius. 

| Muscle Head | Origin | Insertion |
| :--- | :--- | :--- |
| **Humeral head** (Superficial) | Medial epicondyle of the [[humerus]] and the adjacent supra-epicondylar ridge. | Middle of the lateral surface of the [[radius]]. |
| **Ulnar head** (Deep) | Medial side of the coronoid process of the [[ulna]]. | Middle of the lateral surface of the radius. |

### Innervation and Actions
| Nerve Supply | Actions |
| :--- | :--- |
| [[Median nerve]] (nerve roots C6, C7). | Primary action is pronation of the forearm. <br> Weakly flexes the forearm at the [[elbow joint]]. |

### Key Anatomical Relations
*   **Cubital Fossa Boundary:** The lateral border of the pronator teres forms the medial boundary of the cubital fossa. The apex of the cubital fossa is formed inferiorly where the [[brachioradialis]] crosses over the pronator teres.
*   **Median Nerve:** The median nerve exits the cubital fossa by passing directly between the superficial humeral head and the deep ulnar head of the pronator teres.
*   **Ulnar Artery:** The ulnar artery courses deep to both heads of the pronator teres. Consequently, the deep (ulnar) head of the pronator teres acts as a physical barrier separating the ulnar artery from the median nerve.
*   **Ligament of Struthers:** In approximately 1% of individuals, the ligament of Struthers appears as a ligamentous or muscular extension originating from the humeral head of the pronator teres and passing to a supracondylar process on the humerus.

### Mnemonics
To easily remember the superficial group of the anterior forearm muscles passing from lateral to medial across the forearm, use the following mnemonic:

*   ***"Pretti Found Pamela for Fight"***
    *   **P**retti: Pronator teres
    *   **F**ound: [[Flexor carpi radialis]]
    *   **P**amela: [[Palmaris longus]]
    *   **f**or: [[Flexor carpi ulnaris]]
    *   **F**ight: [[Flexor digitorum superficialis]]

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
