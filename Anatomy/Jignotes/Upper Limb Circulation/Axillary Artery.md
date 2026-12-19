---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Circulation
up: 333
---
# Axillary Artery

The axillary artery is the principal artery of the upper limb. It is the direct continuation of the subclavian artery and provides the vascular supply to the axilla, pectoral region, and the mammary gland. 

### Origin, Course, and Termination
*   **Beginning:** It starts at the outer border of the [[first rib]] as a continuation of the subclavian artery.
*   **Course:** It runs obliquely through the [[axilla]]. The direction varies depending on the position of the arm.
*   **Termination:** It ends at the lower border of the teres major muscle, where it continues distally as the [[brachial artery]]. 

> [!warning] Diagram Alert
> course and relations of the three parts of the axillary artery showing its branches

---

### Parts and Relations
The pectoralis minor muscle crosses the anterior surface of the axillary artery, conveniently dividing it into three distinct parts. The first and second parts are related to the cords of the brachial plexus, whereas the third part is related to the branches of the plexus. 

#### **First Part (Superior/Proximal to Pectoralis Minor)**
Enclosed within the axillary sheath (derived from the prevertebral layer of deep cervical fascia) alongside the [[axillary vein]] and cords of the brachial plexus.

| Aspect | Structures |
| :--- | :--- |
| **Anterior** | Skin, superficial fascia, [[platysma]], supraclavicular nerves, deep fascia, clavicular part of [[pectoralis major]], [[clavipectoral fascia]] (with [[cephalic vein]], lateral pectoral nerve, and thoracoacromial artery), loop communicating lateral and medial pectoral nerves. |
| **Posterior** | 1st intercostal space with external intercostal muscle, 1st and 2nd digitations of [[serratus anterior]] with the nerve to serratus anterior, medial cord of brachial plexus with its medial pectoral branch. |
| **Lateral** | Lateral and posterior cords of the brachial plexus. |
| **Medial** | Axillary vein. |

#### **Second Part (Posterior/Deep to Pectoralis Minor)**

| Aspect | Structures |
| :--- | :--- |
| **Anterior** | Skin, superficial fascia, deep fascia, pectoralis major, [[pectoralis minor]]. |
| **Posterior** | Posterior cord of the brachial plexus, [[subscapularis]]. |
| **Lateral** | Lateral cord of the brachial plexus, [[coracobrachialis]]. |
| **Medial** | Medial cord of the brachial plexus, medial pectoral nerve, axillary vein. |

#### **Third Part (Inferior/Distal to Pectoralis Minor)**

| Aspect | Structures |
| :--- | :--- |
| **Anterior** | Skin, superficial fascia, deep fascia. Upper part: pectoralis major, medial root of [[median nerve]]. |
| **Posterior** | [[Radial nerve]]. Upper part: [[axillary nerve]], subscapularis. Lower part: tendons of [[latissimus dorsi]] and [[teres major]]. |
| **Lateral** | Coracobrachialis. Upper part: [[musculocutaneous nerve]], lateral root of median nerve. Lower part: trunk of median nerve. |
| **Medial** | Axillary vein. Between artery and vein: medial cutaneous nerve of forearm and [[ulnar nerve]]. Medial to vein: medial cutaneous nerve of arm. |

---

### Branches
The branches arise corresponding to the part of the artery (1st part = 1 branch, 2nd part = 2 branches, 3rd part = 3 branches).

1.  **First Part:**
    *   **Superior thoracic artery:** Supplies the upper part of the thoracic wall and the pectoral muscles.
2.  **Second Part:**
    *   **Thoracoacromial artery (Acromiothoracic artery):** Pierces the clavipectoral fascia and immediately divides into four branches: deltoid, acromial, clavicular, and pectoral. It supplies the pectoral and deltoid muscles.
    *   **Lateral thoracic artery:** Runs along the inferolateral border of the pectoralis minor. It supplies the muscles of the thoracic wall and is notably large in females, providing lateral mammary branches to the mammary gland.
3.  **Third Part:**
    *   **Subscapular artery:** The largest branch of the axillary artery. It runs along the muscles of the posterior wall of the axilla (teres major, latissimus dorsi, subscapularis) and takes part in the anastomoses around the [[scapula]].
    *   **Anterior circumflex humeral artery:** Passes on the anterior aspect of the intertubercular sulcus of the humerus. Supplies the [[shoulder joint]] and adjacent muscles, and anastomoses with the posterior circumflex humeral artery.
    *   **Posterior circumflex humeral artery:** Larger than the anterior, it passes backwards through the quadrangular space accompanied by the axillary nerve. It supplies the overlying [[deltoid]], skin, and the shoulder joint.

> **Mnemonics for Branches:**
> *Branches of the Axillary Artery:* "**S**lap **T**he **L**awyer **S**ave **A** **P**atient"
> **S**uperior thoracic, **T**horacoacromial, **L**ateral thoracic, **S**ubscapular, **A**nterior circumflex humeral, **P**osterior circumflex humeral.
> 
> *Branches of the Thoracoacromial Artery:* "**ABCD**"
> **A**cromial, **B**reast (pectoral), **C**lavicular, **D**eltoid.

---

### Surface Marking
To mark the axillary artery on the surface:
1.  Abduct the arm at 90 degrees to the trunk with the palm directed upwards.
2.  **Point 1:** Mark the midpoint of the [[clavicle]].
3.  **Point 2:** Mark the lower limit of the lateral wall of the axilla (the junction of the anterior and middle thirds of the outer axillary wall), where arterial pulsations can be palpated. 
4.  Join these two points with a broad straight line. 

---

### Clinical Anatomy
*   **Arterial Palpation and Compression:** Axillary arterial pulsations can be distinctly felt against the lower part of the lateral wall of the axilla. In cases of severe bleeding from the distal part of the upper limb (e.g., injuries or amputations), the artery can be effectively compressed against the [[humerus]] in this region to arrest the hemorrhage.
*   **Collateral Circulation:** The anastomotic networks around the scapula and proximal humerus (formed by branches of the subclavian artery, axillary artery, and brachial artery) offer a vital collateral circulation. If the axillary artery is gradually blocked between the origin of these branches, blood flow to the upper limb can be maintained. However, in the event of an acute occlusion (e.g., intimal separation/dissection linked to brachial plexus traction), these potential anastomoses are not immediately reliable, leading to a poorly perfused, acutely ischemic limb.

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
