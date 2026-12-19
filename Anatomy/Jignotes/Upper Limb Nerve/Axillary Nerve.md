---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Nerve
up: 351
---

# Axillary Nerve

## Origin and Root Value
*   The axillary nerve (also known as the **circumflex nerve** or **surgeon's nerve**) is the smaller terminal branch of the posterior cord of the brachial plexus.
*   **Root Value**: It derives its fibers from the ventral rami of the **C5 and C6** segments of the spinal cord.

## Course and Relations
The axillary nerve has a relatively short but clinically significant course through the [[axilla]] and the posterior scapular region:
1.  **In the Axilla**: It originates in the lower part of the axilla from the posterior cord.
2.  **Exit via Quadrangular Space**: The nerve leaves the axilla by passing backwards through the quadrangular space. In this space, it lies directly below the capsule of the [[shoulder joint]] and is accompanied by the posterior circumflex humeral vessels.
3.  **Winding around the Humerus**: Upon exiting the quadrangular space, it passes behind the surgical neck of humerus and divides into its terminal anterior and posterior branches. 

> [!warning] Diagram Alert
> course of the axillary nerve passing through the quadrangular space along with posterior circumflex humeral vessels

### Relations in the Quadrangular Space
Within the quadrangular space, the axillary nerve maintains the following precise boundaries:
*   **Superiorly**: [[subscapularis]] (anteriorly) or [[teres minor]] (posteriorly), and the lowest part of the capsule of the shoulder joint.
*   **Inferiorly**: [[teres major]] muscle.
*   **Medially**: Long head of the [[triceps brachii]] muscle.
*   **Laterally**: surgical neck of humerus.

## Branches and Distribution

The axillary nerve branches primarily in the quadrangular space into an anterior and a posterior division. 

| Branch Type | Division / Origin | Distribution / Characteristics |
| :--- | :--- | :--- |
| **Muscular** | *Anterior branch* | Winds around the surgical neck of humerus deep to the deltoid muscle and supplies it. |
| **Muscular** | *Posterior branch* | Supplies the posterior part of the [[deltoid]] and the teres minor muscle. *Note: The nerve to the teres minor bears a distinctive pseudoganglion (composed of fibrous tissue and fat without neurons)*. |
| **Cutaneous** | *Posterior branch* | Pierces the deep fascia at the lower posterior border of the deltoid to continue as the **upper lateral cutaneous nerve of arm**. It supplies the skin covering the lower half of the deltoid muscle. |
| **Articular** | *Main trunk* | Gives articular branches to the shoulder joint. |

## Surface Marking
The axillary nerve and its divisions can be marked on the surface as a horizontal line on the deltoid muscle, situated exactly **2 cm above the midpoint** between the tip of the acromion process and the insertion of the deltoid on the humerus.

## Clinical Anatomy 

### 1. Axillary Nerve Injury / Paralysis
The axillary nerve is highly susceptible to injury due to its intimate relation to the bone and joint.
*   **Common Causes**: 
    *   Fractures of the surgical neck of humerus.
    *   Dislocations of the shoulder joint.
    *   Incorrectly placed intramuscular injections in the deltoid (injections should be placed in the middle of the muscle, not the upper part).
*   **Motor Deficit**: Injury leads to paralysis of the deltoid and teres minor muscles. This manifests clinically as a **loss of abduction** of the arm at the shoulder joint from 0 to 90 degrees. 
*   **Sensory Deficit**: There is a distinct localized sensory loss over the lower half of the deltoid muscle. This specific patch of cutaneous anesthesia is classically referred to as the **regimental-badge area**. 

> [!warning] Diagram Alert
> lateral view of the arm demonstrating sensory loss over the lower half of the deltoid muscle indicating the regimental-badge area

### Mnemonics for Exam Readiness

*   **M-CAT** (To remember the types of branches of any nerve/artery):
    *   **M**uscular
    *   **C**utaneous
    *   **A**rticular
    *   **T**erminal
*   **ARM** Fracture (To recall which nerves are injured at different levels of the humerus):
    *   **A**xillary nerve $\rightarrow$ Neck of humerus
    *   **R**adial nerve $\rightarrow$ Mid-shaft
    *   **M**edian/Ulnar nerve $\rightarrow$ Distal end (Ulnar is behind the medial epicondyle)
*   **STAR** (To recall the branches of the posterior cord of the brachial plexus):
    *   **S**ubscapular (upper and lower)
    *   **T**horacodorsal
    *   **A**xillary
    *   **R**adial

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
