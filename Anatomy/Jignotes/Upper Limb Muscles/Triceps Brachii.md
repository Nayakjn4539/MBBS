---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 385
---

# Triceps Brachii

The triceps brachii is the large, powerful muscle that entirely makes up the posterior compartment of the arm. It acts as the only active extensor of the [[elbow joint]], as gravity extends the joint passively. 

> [!warning] Diagram Alert
> posterior view of the arm showing the three heads of the triceps brachii muscle and its relation to the radial groove and olecranon process

#### Muscle Attachments and Nerve Supply
The triceps brachii consists of three heads: the long head, lateral head, and medial head. 

| Muscle Head | Origin | Insertion | Nerve Supply | Action |
| :--- | :--- | :--- | :--- | :--- |
| **Long head of triceps brachii** | Infraglenoid tubercle of the [[scapula]] (it is the longest of the three heads). | The common tendon is inserted into the posterior part of the superior surface of the olecranon process of the [[ulna]] and the [[deep fascia]] of the forearm. | [[Radial nerve]] (C7, C8). | Powerful extensor of the elbow joint. The long head also supports the head of humerus in the abducted position and acts as a weak extensor of the [[shoulder joint]]. |
| **Lateral head of triceps brachii** | Oblique ridge on the upper part of the posterior surface of the shaft of humerus (above the radial groove). | ^ | Radial nerve (C7, C8). | ^ |
| **Medial head of triceps brachii** | Large triangular area on the posterior surface of the [[humerus]] below the radial groove, and the medial and lateral [[intermuscular septa]]. | ^ | Radial nerve (C7, C8). | ^ |

#### Anatomical Relations and Intermuscular Spaces
The long head of triceps brachii plays a crucial role in forming the boundaries of the intermuscular spaces in the scapular region:
*   It descends between the [[teres minor]] and [[teres major]], dividing the wedge-shaped interval between them and the humerus into the quadrangular space and upper triangular space.
*   Lower down, its lateral border forms the medial boundary of the lower triangular space. 
*   The radial nerve and profunda brachii vessels pass between the long head and the medial border of the humerus. They then lie in the radial groove of the humerus, sandwiched between the lateral head above and the medial head below.

#### Clinical Anatomy
*   **Testing the Muscle:** The physician firmly holds the flexed forearm and asks the patient to extend the elbow joint against resistance. The contracting triceps brachii can be easily felt and seen.
*   **Triceps Tendon Reflex:** The triceps jerk reflex is elicited by tapping the triceps tendon to test the spinal segments C6, C7, and C8.
*   **[[Radial Nerve Injury]]:** In injuries to the radial nerve within the radial groove (e.g., mid-shaft fracture of humerus), the triceps brachii usually escapes complete [[paralysis]]. This is because the branches supplying the long head and lateral head arise higher up in the [[axilla]], before the nerve enters the spiral groove. 

#### Mnemonics
*   **Mnemonic for muscles supplied by the Radial nerve: "BEST muscles"**
    *   **B** - [[Brachioradialis]]
    *   **E** - Extensors of wrist and fingers
    *   **S** - [[Supinator]]
    *   **T** - **Triceps brachii**

*   **Mnemonic to remember Triceps Origins on Humerus:** **"L.A. M.B."** 
    *   **L**ateral head = **A**bove the radial groove
    *   **M**edial head = **B**elow the radial groove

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
