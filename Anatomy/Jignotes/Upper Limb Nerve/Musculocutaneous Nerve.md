---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Nerve
up: 361
---

# Musculocutaneous Nerve

The musculocutaneous nerve is the principal nerve supplying the anterior or flexor compartment of the arm. It continues below the [[elbow joint]] as the lateral cutaneous nerve of forearm. 

#### Origin and Root Value
*   **Origin:** It arises as a terminal branch of the lateral cord of the brachial plexus within the lower part of the [[axilla]], precisely at the lower border of the [[pectoralis minor]] muscle.
*   **Root Value:** The nerve is formed by the ventral rami of the C5, C6, and C7 segments of the [[spinal cord]].

> [!warning] Diagram Alert
> anatomical course and branches of the musculocutaneous nerve from the brachial plexus to the forearm

#### Course and Relations
1.  **In the Axilla:** The nerve accompanies the third part of the [[axillary artery]], lying lateral to it. 
2.  **In the Arm:** It enters the front of the arm by piercing the [[coracobrachialis]] muscle. 
3.  **Descent:** After piercing the coracobrachialis, it passes obliquely downwards and laterally, traveling in the intermuscular fascial septum between the [[biceps brachii]] anteriorly and the [[brachialis]] posteriorly. 
4.  **Termination:** Approximately 2.5 cm above the crease of the elbow, the nerve pierces the deep fascia to become superficial. From this point onwards, it continues as the lateral cutaneous nerve of forearm.

#### Branches and Distribution

The musculocutaneous nerve gives off muscular, cutaneous, articular, and vascular branches along its course.

| Branch Type | Distribution / Supply |
| :--- | :--- |
| **Muscular** | Supplies the coracobrachialis, long head of biceps brachii, short head of biceps brachii, and the brachialis. |
| **Cutaneous** | As the lateral cutaneous nerve of forearm, it supplies the skin on the lateral side of the forearm (both anterior and posterior aspects). |
| **Articular** | Sends twigs to the anterior aspect of the elbow joint. |
| **Vascular** | Provides a small branch to the [[humerus]] that enters the bone shaft accompanying the nutrient artery. |

*Mnemonics:* To remember the motor supply of the musculocutaneous nerve, use the mnemonic **BBC**:
*   **B**iceps brachii
*   **B**rachialis
*   **C**oracobrachialis

*Note on Communications:* Through the lateral cutaneous nerve of forearm, it communicates with the superficial branch of the [[radial nerve]], the posterior cutaneous nerve of forearm, and the palmar cutaneous branch of the [[median nerve]].

#### Clinical Anatomy and Pathology

Injuries to the musculocutaneous nerve are relatively rare due to its protected course deep within the muscular compartment of the arm. 

*   **Motor Loss:** Complete lesions lead to paralysis of the coracobrachialis, biceps brachii, and brachialis. This results in a profound weakness of flexion at the elbow joint and severely impairs supination of the forearm. However, elbow flexion is not completely lost because the [[brachioradialis]] and the [[supinator]] muscles (innervated by the radial nerve) can still perform these movements. 
*   **Sensory Loss:** Damage to the nerve results in a localized sensory deficit (anesthesia) along the lateral aspect of the forearm, matching the distribution of the lateral cutaneous nerve of forearm.
*   **Neurological Testing (Biceps reflex):** The integrity of the musculocutaneous nerve and the C5-C6 spinal segments is tested clinically via the biceps reflex. The physician taps the tendon of the biceps brachii with the patient's forearm pronated and partially extended. A normal reflex produces a brisk, jerk-like flexion of the elbow joint. 

#### Surface Marking
To mark the projection of the musculocutaneous nerve on the skin:
1.  Identify and mark a point 5 cm below the coracoid process.
2.  Mark the midpoint of the muscular elevation caused by the biceps brachii.
3.  Place a third point just lateral to the tendon of the biceps brachii at the level of the lateral epicondyle.
4.  Join these points to outline the course of the nerve.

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
