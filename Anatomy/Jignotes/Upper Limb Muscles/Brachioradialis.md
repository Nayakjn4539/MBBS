---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 396
---

# Brachioradialis

The brachioradialis is a superficial muscle of the posterior compartment of the forearm that paradoxically acts primarily as a flexor of the [[elbow joint]]. 

#### Anatomical Attachments and Innervation

| Feature | Description |
| :--- | :--- |
| **Origin** | Upper two-thirds of the lateral supracondylar ridge of the [[humerus]] and the anterior surface of the lateral intermuscular septum. |
| **Insertion** | Lateral side of the distal end of the [[radius]], just proximal to the styloid process. |
| **Nerve Supply** | [[Radial nerve]] ([[C5 spinal nerve|C5]], [[C6 spinal nerve|C6]]). |
| **Action** | Powerful flexor of the forearm at the elbow joint. It is most efficient when the forearm is oriented in a midprone position. |

> [!warning] Diagram Alert
> Anterior and lateral views of the upper limb demonstrating the origin, insertion, and topographical relationships of the brachioradialis muscle

#### Topographical Relations
*   **[[Cubital Fossa]]:** The medial border of the brachioradialis forms the lateral boundary of the cubital fossa. 
*   **Nerve Relations:** The radial nerve lies deep to (behind) the brachioradialis within the cubital fossa before dividing into its deep and superficial branches. 
*   **Vascular Relations:** In the lower half of the forearm, the muscle belly and its tendon overlap the radial artery and the superficial branch of the radial nerve. 
*   **Mobile Wad of Henry:** The brachioradialis, along with the [[extensor carpi radialis longus]] and [[extensor carpi radialis brevis]], forms a fleshy muscular mass below the lateral epicondyle of the humerus known as the "mobile wad of Henry". This wad is tethered by the radial recurrent artery.

#### Clinical Anatomy
*   **Brachioradialis Reflex:** Tapping the tendon of the brachioradialis near its insertion at the distal radius elicits a reflex contraction (elbow flexion). This is a vital clinical test used to evaluate the integrity of the C5 spinal segment and C6 spinal segment.
*   **Surgical Landmark:** The anterior margin of the brachioradialis is frequently utilized by orthopedic surgeons to define the anterior approach to the radius (Henry's approach).
*   **Nerve Exceptions:** It is clinically notable because it disobeys the general rule of upper limb innervation. It is a flexor muscle but is innervated by the radial nerve, which otherwise almost exclusively supplies extensor muscles.

#### Mnemonics

**1. The "Beer Raising" Muscle**
To remember its primary action and optimal position:
The **B**rachio**R**adialis is the **B**eer **R**aising muscle—it flexes the elbow best when the hand is oriented like it's holding a beer mug (midprone position).

**2. The "BEST" Rule for the Radial Nerve**
To remember the major muscles supplied by the radial nerve:
*   **B** - Brachioradialis
*   **E** - Extensors 
*   **S** - [[Supinator]]
*   **T** - [[Triceps brachii]].

**3. "Breaks Rule"**
*   **B**rachio**R**adialis **B**reaks **R**ule: It’s a flexor, but the Radial nerve supplies it.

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
