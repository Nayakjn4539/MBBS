---
status: pending
tags: []
subject: Anatomy
topic: Thorax
up: 471
---

# Thoracic Duct

### Thoracic Duct: Overview and Characteristics
The thoracic duct is the largest lymphatic vessel in the human body. It is a vital component of the lymphatic system, responsible for conveying [[lymph]] from the majority of the entire body back into the venous circulation. 

*   **Length:** Approximately 45 cm (18 inches) long.
*   **Appearance:** It has a characteristic beaded appearance due to the presence of numerous lymphatic valves within its lumen.

> [!warning] Diagram Alert
> schematic representation of the course, relations, and termination of the thoracic duct from the abdomen to the root of the neck

### Area of Drainage
The thoracic duct drains a massive portion of the body, but it is important to distinguish its territory from that of the right lymphatic duct.

| Drained by Thoracic Duct | Drained by Right Lymphatic Duct |
| :--- | :--- |
| Both lower limbs | Right side of the head and neck |
| Abdomen and pelvis | Right upper limb |
| Left side of the thorax | Right side of the thorax and right half of the heart |
| Left side of the head and neck | Parts of the right lung and left lung |
| Left upper limb | Part of the convex surface of the liver |

### Origin and Course
The course of the thoracic duct spans across the abdominal cavity, thoracic cavity, and the root of the neck. It features a highly variable origin, course, and length.

**1. Origin (Abdomen)**
*   The thoracic duct begins as a superior continuation of the upper end of the [[cisterna chyli]]. 
*   The cisterna chyli is a dilated lymphatic sac formed by the joining of the intestinal lymphatic trunk and two lumbar lymphatic trunks.
*   It typically originates anterior to the body of the first or second lumbar vertebra (L1/L2) or near the lower border of the twelfth thoracic vertebra (T12).

**2. Entry into Thorax**
*   It enters the thorax by passing through the aortic opening of the respiratory diaphragm (at the T12 level).

**3. Ascend in the [[Posterior Mediastinum]]**
*   It ascends through the posterior mediastinum, lying to the right of the midline.
*   It runs anterior to the lower eight [[thoracic vertebrae]] and their intervening discs.
*   *Mnemonic:* **"The Duck between two Gooses"** – The thoracic duct (duck) swims between the [[azygos vein]] on the right (goose) and the descending thoracic aorta on the left (goose).

**4. The Shift (T5 Level)**
*   At the level of the fifth or sixth thoracic vertebra (T5/T6), the duct crosses over the vertebral column from the right to the left side, passing posterior to the [[oesophagus]]. 
*   *Mnemonic:* **"At T5, the duct Takes a Turn to the left."**

**5. Ascend in the [[Superior Mediastinum]]**
*   After crossing to the left, it continues superiorly into the superior mediastinum.
*   It passes posterior to the [[arch of aorta]] and adjacent to the left side of the oesophagus, eventually running posterior to the left subclavian artery.

**6. Course in the Neck**
*   In the root of the neck, the thoracic duct forms an arch rising about 3 to 4 cm above the [[clavicle]].
*   It crosses anterior to the vertebral vessels, the left sympathetic trunk, the left thyrocervical trunk, and the left phrenic nerve.

### Anatomical Relations

#### In the Superior Mediastinum
| Aspect | Related Structures |
| :--- | :--- |
| **Anteriorly** | Arch of aorta, origin of the left subclavian artery |
| **Posteriorly** | Vertebral column |
| **To the right** | Oesophagus |
| **To the left** | Mediastinal pleura |

#### In the Neck (The Arch)
| Aspect | Related Structures |
| :--- | :--- |
| **Anteriorly** | Left common carotid artery, left vagus nerve, left internal jugular vein |
| **Posteriorly** | [[Vertebral artery]] and vertebral vein, [[sympathetic trunk]], [[thyrocervical trunk]] and its branches, left phrenic nerve, medial border of the [[scalenus anterior]], and prevertebral fascia |

### Termination and Tributaries
*   **Termination:** The duct descends anteriorly to empty into the venous circulation at the junction of the left internal jugular vein and the left subclavian vein (the jugulosubclavian junction). Occasionally, it may drain directly into the left brachiocephalic vein.
*   **Major Tributaries in the Neck:** Before its termination, it receives the left jugular trunk (draining the left side of the head and neck), the left subclavian trunk (draining the left upper limb), and sometimes the left bronchomediastinal trunk (draining the left half of the thoracic structures, though this trunk often enters the left subclavian vein directly).

### Surface Marking
The surface projection of the thoracic duct is delineated by joining the following points:
1.  **Point 1:** 2 cm above the transpyloric plane, slightly to the right of the median plane.
2.  **Point 2:** 2 cm to the right of the median plane, just below the manubriosternal angle.
3.  **Point 3:** Directly across to the left side at the same level.
4.  **Point 4:** 2.5 cm above the left clavicle, 2 cm from the median plane.
5.  **Point 5:** Just above the sternal angle, 1.3 cm to the left of the median plane.

### Clinical Anatomy

*   **Chylothorax:** An inadvertent incision or transection of the duct (common in trans-hiatal and thoracoscopic surgery due to limited field of view) can lead to the leakage of chyle into the pleural cavity.
*   **Composition of Chyle:** Chyle is highly enriched with lipids, proteins, [[T lymphocytes]] (400 to 6800 cells/μl), [[immunoglobulins]], and fat-soluble vitamins. Thus, massive leakage produces a severe, progressive nutritional and immune deficit.
*   **Diagnosis of Injury:** Postoperative injury should be suspected if there is an enlarging mediastinal silhouette on serial chest radiographs or significant drainage of milky-looking fluid from surgical drains. Diagnosis is confirmed by electrophoretic detection of [[chylomicrons]] in the [[pleural fluid]].
*   **Management:** While postoperative chylous effusions resulting from tributary damage are usually self-limiting, damage to the main duct may require deliberate surgical ligation, typically performed in the lower thorax.
*   **Vulnerability in the Neck:** The duct is also at high risk of iatrogenic injury during a left cervical approach for exposing the vertebral artery, subclavian artery, or the cervicothoracic sympathetic ganglion (stellate ganglion).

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
