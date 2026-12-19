---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb
up: 305
---
# Axilla

The axilla (armpit) is a pyramidal space situated between the upper part of the arm and the chest wall. It serves as a major passageway (the cervicoaxillary canal) for neurovascular structures travelling from the root of the neck to the upper limb.

### Boundaries of the Axilla
The axilla resembles a four-sided pyramid, presenting an apex, a base, and four distinct walls. 

> [!warning] Diagram Alert
> Pyramidal structure of the axilla showing the apex, base, and the four walls with their constituent muscles and bones

*   **Apex (Cervicoaxillary canal)**: Directed upwards and medially towards the root of the neck. It is a truncated, triangular interval bounded by:
    *   *Anteriorly*: Posterior surface of the [[clavicle]].
    *   *Posteriorly*: Superior border of the [[scapula]] and medial aspect of the coracoid process.
    *   *Medially*: Outer border of the [[first rib]].
*   **Base (Floor)**: Directed downwards, convex upwards. Formed by the [[skin]], [[superficial fascia]], and the dense axillary fascia.
*   **Anterior Wall**: Formed by:
    1.  [[Pectoralis major]] (in front).
    2.  [[Clavipectoral fascia]].
    3.  [[Pectoralis minor]].
*   **Posterior Wall**: Formed by:
    1.  [[Subscapularis]] (above).
    2.  [[Teres major]] (below).
    3.  [[Latissimus dorsi]] (below).
*   **Medial Wall**: Formed by:
    1.  Upper four [[ribs]] with their associated intercostal muscles.
    2.  Upper part of the serratus anterior muscle.
*   **Lateral Wall**: Very narrow due to the convergence of the anterior and posterior walls. Formed by:
    1.  Upper part of the shaft of the [[humerus]] (in the region of the bicipital groove).
    2.  [[Coracobrachialis]] and short head of the [[biceps brachii]].

### Contents of the Axilla
The axilla is densely packed with fibrofatty tissue and critical neurovascular bundles:
1.  [[Axillary artery]] and its branches.
2.  [[Axillary vein]] and its tributaries.
3.  Infraclavicular part of the brachial plexus (cords and their branches).
4.  Five groups of axillary lymph nodes and their associated lymphatic vessels.
5.  Long thoracic nerve (supplying the [[serratus anterior]]) and intercostobrachial nerve.
6.  Axillary fat and areolar tissue.

### Blood Supply
#### Axillary Artery
The axillary artery is the continuation of the subclavian artery. It begins at the outer border of the first rib and terminates at the lower border of the teres major muscle, where it continues as the [[brachial artery]]. 

The pectoralis minor crosses anterior to the artery, dividing it anatomically into three parts:
*   **First Part** (superior to the muscle): Gives off 1 branch.
    *   Superior thoracic artery.
*   **Second Part** (posterior to the muscle): Gives off 2 branches.
    *   Thoracoacromial artery.
    *   Lateral thoracic artery.
*   **Third Part** (inferior to the muscle): Gives off 3 branches.
    *   Subscapular artery (the largest branch).
    *   Anterior circumflex humeral artery.
    *   Posterior circumflex humeral artery.

**Mnemonic for Axillary Artery Branches:**
*“**S**lap **T**he **L**awyer **S**ave **A** **P**atient”*
*(**S**uperior thoracic, **T**horacoacromial, **L**ateral thoracic, **S**ubscapular, **A**nterior circumflex humeral, **P**osterior circumflex humeral)*

#### Axillary Vein
The axillary vein is the direct continuation of the [[basilic vein]]. 
*   It begins at the lower border of the teres major muscle and is joined by the venae comitantes of the brachial artery.
*   It courses on the medial side of the axillary artery.
*   At the outer border of the first rib, it becomes the [[subclavian vein]].
*   *Tributaries*: It receives veins corresponding to the branches of the axillary artery, as well as the [[cephalic vein]].

### Lymphatic Drainage
The axillary lymph nodes (20 to 30 in number) are scattered within the axillary fat and drain the upper limb, the [[breast]], and the anterior/posterior body walls above the level of the [[umbilicus]]. They are arranged into five groups:

| Node Group | Location | Drainage Territory |
| :--- | :--- | :--- |
| **Anterior (Pectoral) nodes** | Lower border of pectoralis minor along lateral thoracic vessels | Anterior chest wall and most of the breast |
| **Posterior (Subscapular) nodes** | Lower margin of posterior wall along subscapular vessels | Posterior body wall and posterior neck |
| **Lateral (Humeral) nodes** | Posteromedial to the axillary vein | Most of the upper limb |
| **Central nodes** | Within the axillary fat | Receives lymph from the Anterior, Posterior, and Lateral groups |
| **Apical (Infraclavicular) nodes** | Behind and above pectoralis minor, medial to axillary vein | Receives lymph from the Central group; drains into the subclavian lymph trunk |

> [!warning] Diagram Alert
> Flowchart demonstrating lymphatic drainage pathways through the 5 axillary lymph node groups

### Clinical Correlations

*   **Carcinoma of the breast and Metastasis**: The axillary lymph nodes receive 75% of the lymphatic drainage from the mammary gland. Infections or malignant growths in the breast frequently metastasize to these nodes (primarily the anterior and central groups), leading to palpable lymphadenopathy. Bimanual examination of the axilla is essential in staging [[breast cancer]].
*   **Axillary Abscess**: The axilla contains abundant hair follicles and [[sebaceous glands]], making it a common site for boils and infections. Due to the tight fascial arrangements, an axillary abscess should be incised through the floor of the axilla, midway between the anterior and posterior axillary folds and closer to the medial wall, to avoid catastrophic injury to the main [[blood vessels]] located on the lateral, anterior, and posterior walls.
*   **Axillary Arterial Pulsations and Compression**: The axillary artery can be palpated against the lower part of the lateral wall of the axilla (shaft of the humerus). In cases of severe bleeding from the distal upper limb, the artery can be effectively compressed against the humerus at this site to control hemorrhage.
*   **[[Brachial Plexus Injuries]]**: Infraclavicular lesions or traction injuries during delivery or trauma can affect the cords of the brachial plexus housed in the axilla, presenting with severe sensory and motor deficits corresponding to the affected nerve branches (e.g., Erb's paralysis or Klumpke's paralysis).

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
