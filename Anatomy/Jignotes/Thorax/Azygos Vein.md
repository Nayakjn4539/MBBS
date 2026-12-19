---
status: pending
tags: []
subject: Anatomy
topic: Thorax
up: 461
---

# Azygos Vein

### Introduction and Overview

The azygos vein (meaning "unpaired") is a prominent venous channel that primarily drains the [[thoracic wall]] and upper lumbar regions. It serves as a crucial collateral channel connecting the [[superior vena cava]] (SVC) and [[inferior vena cava]] (IVC). It occupies the upper part of the posterior abdominal wall and the [[posterior mediastinum]], effectively bridging the caval venous system, portal venous system, and vertebral venous system.

> [!warning] Diagram Alert
> course and relations of the azygos vein showing its formation, tributaries, and termination into the superior vena cava

### Formation

The azygos vein is typically formed by the convergence of three veins:
1.  **Lumbar azygos vein**: Often regarded as the abdominal part of the azygos vein. It lies to the right of the lumbar vertebrae and communicates inferiorly with the inferior vena cava.
2.  **Right subcostal vein**: Accompanies the corresponding subcostal artery.
3.  **Right ascending lumbar vein**: Formed by vertical anastomoses that connect the lumbar veins.

*Note: In some cases, it may be formed solely by the union of the right subcostal vein and the right ascending lumbar vein.*

### Course and Pathway

*   **Entry into Thorax:** The azygos vein enters the thoracic cavity by passing through the aortic opening of the [[diaphragm]] at the level of the 12th thoracic vertebra (T12).
*   **Ascent:** It ascends vertically on the right side of the vertebral column within the posterior mediastinum up to the level of the 4th thoracic vertebra (T4). 
*   **Termination:** At the T4 level, it arches anteriorly over the root of the right lung to end by joining the posterior aspect of the superior vena cava, just before the SVC pierces the [[fibrous pericardium]].

### Anatomical Relations

The relations of the azygos vein as it ascends in the thorax are highly critical for surgical and radiological orientation:

| Aspect | Related Structures |
| :--- | :--- |
| **Anterior** | Lower part of the esophagus. |
| **Posterior** | Lower eight [[thoracic vertebrae]], intervening intervertebral discs, and right posterior intercostal arteries. |
| **Right Lateral** | [[Right lung]], parietal pleura, and greater splanchnic nerve. |
| **Left Lateral (Lower part)** | [[Thoracic duct]] and descending thoracic aorta. |
| **Left Lateral (Upper part)** | Esophagus, [[trachea]], and right vagus nerve. |

### Tributaries

The azygos vein receives venous drainage from multiple structures in the thorax:
*   **Right superior intercostal vein**: Formed by the union of the 2nd, 3rd, and 4th [[posterior intercostal veins]].
*   **5th to 11th right posterior intercostal veins**.
*   **[[Hemiazygos vein]]**: Crosses over from the left to join the azygos at the level of the lower border of the 8th thoracic vertebra (T8).
*   **[[Accessory hemiazygos vein]]**: Crosses over from the left to join at the level of the upper border of T8.
*   **Right bronchial vein**: Drains into the azygos near its terminal arch.
*   **Visceral branches**: Several esophageal veins, mediastinal veins, and pericardial veins.

*Mnemonic to remember main venous tributaries: **"S-H-A-R-E"***
*   **S**uperior intercostal vein (Right)
*   **H**emiazygos vein
*   **A**ccessory hemiazygos vein
*   **R**ight posterior intercostal veins (5th to 11th)
*   **E**sophageal / Extrapulmonary (bronchial, mediastinal) veins

### Embryological Development

The vertical portion of the azygos vein is developmentally derived from the **vein of the right azygos line**. The cranial-most part of the vein, including the arch where it opens into the superior vena cava, is derived from the cranial portion of the **right posterior cardinal vein**. 

### Clinical Anatomy

#### Portosystemic Anastomoses and Collateral Circulation
*   **Obstruction of Venae Cavae**: If the inferior vena cava is congenitally interrupted or suffers an acquired thrombosis, the azygos venous system serves as a vital alternative pathway for venous drainage to the heart.
*   **SVC Obstruction**:
    *   *Before the entry of vena azygos:* The azygos vein becomes the primary collateral channel transmitting blood from the upper half of the body down into the IVC system or routing collateral thoracic flow back up into the distal SVC.
    *   *After the entry of vena azygos:* Blood flow in the azygos vein reverses, carrying blood downward to connect with the inferior vena cava.

#### Azygos Lobe
*   Occasionally, an embryological variant occurs where a higher-than-usual azygos arch travels directly *through* the apical region of the superior lobe of the right lung rather than over the hilum.
*   It drags along a fold of four pleural layers (two parietal, two visceral) called the **mesoazygos** or **accessory azygos fissure**, which isolates a medial portion of the right upper lobe known as the **azygos lobe**.
*   **Radiographic significance**: The aberrant azygos vein within the fissure casts a distinct comma-shaped shadow on a chest radiograph, presenting as a lung "pseudo-nodule". This must not be mistaken for early [[lung carcinoma]] or metastatic lymphadenopathy.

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
