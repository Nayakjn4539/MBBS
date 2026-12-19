---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 384
---
# Posterior Compartment of Arm

### Boundaries and Compartmentalization
The arm is divided into distinct anterior (flexor) and posterior (extensor) compartments by extensions of the deep fascia known as the medial intermuscular septum and [[lateral intermuscular septum]]. 

### Contents of the Posterior Compartment
*   **Muscle:** Triceps brachii muscle
*   **Nerves:** [[Radial nerve]] and [[ulnar nerve]] (in the distal portion)
*   **Blood Vessels:** [[Profunda brachii artery]] and superior ulnar collateral artery

> [!warning] Diagram Alert
> Cross-section of the distal arm showing the anterior and posterior compartments divided by medial and lateral intermuscular septa, highlighting the triceps brachii muscle, radial nerve, and profunda brachii artery in the posterior compartment

### Muscle of the Posterior Compartment
The sole muscle of the posterior compartment of the arm is the triceps brachii muscle. As its name implies, it consists of three distinct heads: long, lateral, and medial. It is the only active extensor of the [[elbow joint]] (gravity extends the joint passively).

| Muscle | Origin | Insertion | Nerve Supply | Action |
| :--- | :--- | :--- | :--- | :--- |
| **Triceps brachii muscle** | **Long head:** Infraglenoid tubercle of [[scapula]] <br><br>**Lateral head:** Posterior surface of humerus, superior to the radial groove <br><br>**Medial head:** Posterior surface of humerus, inferior to the radial groove | Olecranon of [[ulna]] and fascia of forearm | Radial nerve (C6, C7, C8) | Chief extensor of forearm at the elbow joint; long head is an accessory extensor and adductor of the arm at the [[shoulder joint]] |

### Nerves of the Posterior Compartment

#### Radial nerve
*   **Course:** It enters the posterior compartment from the axilla and runs obliquely downward in the radial groove (spiral groove) on the posterior aspect of the [[humerus]]. It passes between the lateral and medial heads of the triceps brachii muscle.
*   **Exit:** In the lower third of the arm, it pierces the lateral intermuscular septum to pass from the posterior to the anterior compartment, entering the [[cubital fossa]].
*   **Branches:** Before and during its course in the arm, it gives muscular branches to the triceps brachii muscle and cutaneous branches (including the posterior cutaneous nerve of arm, lower lateral cutaneous nerve of arm, and posterior cutaneous nerve of forearm).

#### Ulnar nerve
*   **Course:** The ulnar nerve initially courses in the anterior compartment but pierces the medial intermuscular septum at the level of the insertion of the coracobrachialis muscle to enter the posterior compartment.
*   **Relations:** It descends through the lower part of the posterior compartment to reach the back of the elbow, where it can be easily palpated directly behind the medial epicondyle of humerus.

### Blood Vessels of the Posterior Compartment

#### Profunda brachii artery
*   **Course:** The main arterial supply to the posterior compartment. It accompanies the radial nerve in the radial groove on the posterior surface of the humerus.
*   **Terminal Branches:** It divides into:
    1.  **Radial collateral artery** (anterior descending branch): Pierces the lateral intermuscular septum with the radial nerve.
    2.  **Middle collateral artery** (posterior descending branch): Descends behind the lateral epicondyle.

#### Superior ulnar collateral artery
*   **Course:** Originates from the [[brachial artery]] in the anterior compartment, then pierces the medial intermuscular septum alongside the ulnar nerve to enter the posterior compartment.

### Clinical Anatomy

#### Testing the Triceps brachii muscle
*   To clinically test the triceps brachii muscle, the physician firmly holds the patient's flexed forearm. The patient is asked to extend the elbow against the physician's resistance. The contracting triceps muscle can be clearly seen and palpated.

#### Radial nerve injury
*   **Sites of Lesion:** The radial nerve is highly vulnerable to damage as it lies directly against the bone in the radial groove (e.g., during a mid-shaft fracture of humerus).
*   **Compression Neuropathy:** It can be compressed by sleeping with the arm hanging over the back of a chair (Saturday night palsy) or from the constant pressure of poorly fitted crutches (crutch paralysis).
*   **Clinical Presentation:** Injury results in wrist drop (inability to dorsiflex the hand) and sensory loss on the dorsolateral surface of the hand. 
*   **Triceps Sparing:** In radial nerve injuries occurring at the mid-shaft level, the triceps brachii muscle usually escapes complete paralysis because the muscular branches supplying it arise higher up in the [[axilla]], proximal to the site of injury.

#### Mnemonic: Nerves affected by Fractures of humerus
Remember the acronym **A.R.M.** from superior to inferior parts of the bone:
*   **A**xillary nerve – Surgical neck of humerus
*   **R**adial nerve – Mid-shaft (Radial groove)
*   **U**lnar nerve – Behind the medial epicondyle of humerus

---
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
