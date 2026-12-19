---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Circulation
up: 336
---

# Profunda Brachii Artery

### Origin and Overview
The profunda brachii artery (also known as the deep artery of the arm) is the largest branch of the [[brachial artery]]. It acts as the primary arterial supply to the posterior compartment of the arm. It arises from the posteromedial aspect of the brachial artery, just inferior to the lower border of the [[teres major]] muscle. 

### Course and Relations
*   **Initial Course:** Upon its origin, the artery runs posteriorly, initially passing between the long head and the medial head of the [[triceps brachii]] muscle.
*   **Lower Triangular Space:** Accompanied by the [[radial nerve]], it exits the [[axilla]] and enters the posterior compartment of the arm by passing through the lower triangular space (which is bounded medially by the long head of the triceps brachii, laterally by the medial border of the [[humerus]], and superiorly by the lower border of the teres major).
*   **Radial Groove:** The artery travels inferolaterally alongside the radial nerve within the radial groove (spiral groove) on the posterior surface of the humerus. Throughout this course, it is covered by the lateral head of the triceps brachii.
*   **Termination:** Before piercing the [[lateral intermuscular septum]], the artery terminates by dividing into two major descending branches.

> [!warning] Diagram Alert
> posterior view of the arm showing the course of the profunda brachii artery and radial nerve passing through the lower triangular space and into the radial groove

### Branches and Distribution
The profunda brachii artery primarily supplies the muscles of the posterior arm (such as the triceps brachii) and provides crucial collateral pathways for the [[elbow joint]] and [[shoulder joint]]. 

| Branch | Anatomical Course | Distribution / Anastomosis |
| :--- | :--- | :--- |
| **Anterior descending branch** (or **radial collateral artery**) | Accompanies the radial nerve as it pierces the lateral intermuscular septum to enter the anterior compartment of the arm. It runs in the groove between the [[brachioradialis]] and [[brachialis]] muscles. | Anastomoses with the **radial recurrent artery** in front of the lateral epicondyle of the humerus to supply the elbow joint. |
| **Posterior descending branch** (or **middle collateral artery**) | Descends posterior to the lateral intermuscular septum and remains in the posterior compartment. | Anastomoses with the **interosseous recurrent artery** (from the [[posterior interosseous artery]]) behind the lateral epicondyle. |
| **Deltoid branch** (Ascending branch) | Ascends superiorly between the long head and lateral head of the triceps brachii. | Anastomoses with the descending branch of the **posterior circumflex humeral artery**. |
| **Nutrient artery of the humerus** | Often present; it enters the nutrient foramen located in the radial groove, just posterior to the deltoid tuberosity. | Supplies the [[bone marrow]] and the osseous tissue of the humerus. |

### Clinical Anatomy
*   **Mid-shaft Humeral Fractures:** Because both the profunda brachii artery and the radial nerve lie directly against the bone within the radial groove of the humerus, they are highly vulnerable to traumatic injury in fractures involving the middle of the humeral shaft. Such injuries classically present with wrist drop (from radial nerve damage) and possible localized hematoma or internal hemorrhage.
*   **Collateral Circulation:** The profunda brachii artery establishes a vital alternative blood pathway. If the brachial artery is surgically ligated, occluded, or severely traumatized distal to the origin of the profunda brachii artery, the collateral circulation around the elbow (via the radial collateral artery and middle collateral artery) is generally robust enough to maintain blood perfusion to the forearm and hand. 

### Mnemonics
To easily recall the terminal branches and their specific anastomoses at the elbow, use the mnemonic **"AR-PI"**:
*   **A**nterior descending anastomoses with the **R**adial recurrent artery.
*   **P**osterior descending anastomoses with the **I**nterosseous recurrent artery.

To remember the contents of the radial groove, simply remember **"Deep Radio"**:
*   **Deep**: Deep artery of the arm (profunda brachii artery)
*   **Radio**: Radial nerve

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
