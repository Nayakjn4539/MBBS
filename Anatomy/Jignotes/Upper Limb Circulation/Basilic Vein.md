---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Circulation
up: 341
---

# Basilic Vein

The Basilic vein is a major superficial vein of the upper limb. It is classified as the **postaxial vein** of the upper extremity, making it homologous to the [[short saphenous vein]] of the lower limb. 

#### Origin and Course
The path of the basilic vein travels from the hand up to the axilla, transitioning from a superficial to a deep structure.
1. **Origin:** It originates from the medial end of the [[dorsal venous arch]] on the dorsum of the hand.
2. **Forearm:** It ascends along the back of the medial border of the forearm. 
3. **Elbow:** Near the [[elbow joint]], it winds around the medial border to travel anteriorly. It continues upwards in front of the medial epicondyle of the [[humerus]]. 
4. **Arm:** In the lower half of the arm, it ascends along the medial margin of the [[biceps brachii]] muscle. 
5. **Deep Fascia Penetration:** Upon reaching the middle of the arm, the basilic vein pierces the [[deep fascia]] to course deeply.
6. **Deep Course:** Once deep, it runs upwards along the medial side of the [[brachial artery]].

> [!warning] Diagram Alert
> flowchart showing the origin course and termination of the basilic vein from the dorsal venous arch to the axillary vein

#### Termination
The basilic vein ends at the lower border of the teres major muscle. Here, it joins with the venae comitantes of the brachial artery to form the [[axillary vein]]. 

#### Tributaries and Communications
*   **[[Median cubital vein]]:** Connects the [[cephalic vein]] to the basilic vein anterior to the [[cubital fossa]]. It runs obliquely upwards and medially to drain into the basilic vein.
*   **Median vein of the forearm:** Often drains the palmar venous network and may terminate by joining either the basilic vein or the median cubital vein just distal to the elbow.

#### Important Anatomical Relations
*   **Nerve Relations:** In the roof of the cubital fossa, the basilic vein is closely accompanied by the medial cutaneous nerve of the forearm.
*   **Lymphatic Relations:** The supratrochlear lymph nodes are located immediately next to the basilic vein in the region of the medial supracondylar ridge of the humerus, slightly superior to the elbow joint. When enlarged, these [[lymph nodes]] can be palpated along the path of the vein.
*   **Arterial Relations:** After piercing the deep fascia, it lies medial to the brachial artery. 

#### Clinical Anatomy
*   **Venipuncture and Intravenous Injections:** While the median cubital vein is the primary vein of choice for withdrawing blood or administering intravenous fluids, the basilic vein is the preferred alternative if the median cubital vein is absent. 
*   **Advantage in Cardiac Catheterization:** The basilic vein is a more efficient channel than the cephalic vein because it follows a straight path to form the axillary vein, whereas the cephalic vein bends acutely before draining.
*   **Anomalous Arterial Risk:** Rarely, a high bifurcation of the brachial artery produces an anomalous superficial ulnar artery that runs subcutaneously. This anomalous artery may pass superficial to the bicipital aponeurosis and can be mistakenly punctured during attempts to access the basilic vein or median cubital vein. 

#### Comparative Anatomy
The superficial veins of the upper limb correspond functionally and developmentally to the superficial veins of the lower limb. 

| Upper Limb Vein | Lower Limb Homologue | Embryological Classification |
| :--- | :--- | :--- |
| **Basilic vein** | Short saphenous vein | Postaxial vein |
| **Cephalic vein** | Great saphenous vein | Preaxial vein |

*Mnemonic:* 
To remember the positions of the two major superficial veins in the arm:
**"Ceiling and Basement"**
*   **C**ephalic = **C**eiling (Lateral/Superior-most when arm is abducted)
*   **B**asilic = **B**asement (Medial/Inferior)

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
