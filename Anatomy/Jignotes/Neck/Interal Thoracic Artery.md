---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1128
---
# Interal Thoracic Artery

### Internal Thoracic Artery (Internal Mammary Artery)

The **Internal Thoracic Artery (ITA)**, historically and clinically known as the internal mammary artery, is a major blood vessel that supplies the anterior chest wall and the breasts.

#### Origin and Course
*   **Origin:** It arises from the inferior aspect of the first part of the subclavian artery.
*   **Course:** 
    1.  It descends downwards and enters the thorax. 
    2.  It runs vertically along the lateral margin of the sternum (about 1.25 cm lateral to the sternal edge).
    3.  It passes posterior to the upper six costal cartilages and the intervening internal intercostal muscles.
*   **Termination:** At the level of the **6th intercostal space**, it terminates by bifurcating into two major branches: the musculophrenic artery and the [[superior epigastric artery]].

> [!warning] Diagram Alert
> Course and branches of the internal thoracic artery along the sternum

#### Branches of the Internal Thoracic Artery
The ITA gives off several branches to supply the thoracic wall, mediastinal structures, and the diaphragm.

| **Branch Name** | **Description & Distribution** |
| :--- | :--- |
| **Pericardiophrenic Artery** | Descends through the thorax running closely parallel to the [[phrenic nerve]]; supplies the pericardium and diaphragm. |
| **Mediastinal Branches** | Small twigs that supply the structures in the anterior mediastinum. They act as the principal arterial supply of the thymus gland. |
| **Anterior Intercostal Arteries** | Two branches per space are given off for the **first 6 intercostal spaces**. They run laterally to anastomose with the posterior intercostal arteries. |
| **Perforating Arteries** | Pierce the anterior thoracic wall to supply the overlying skin, muscles, and the breast (particularly enlarged in females during lactation). |
| **Superior Epigastric Artery** | A terminal branch that enters the rectus sheath of the anterior abdominal wall to supply it. |
| **Musculophrenic Artery** | The lateral terminal branch that courses along the costal margin, supplying the diaphragm and giving off anterior intercostal arteries for the 7th to 9th intercostal spaces. |

#### Surface Marking
To locate the internal thoracic artery on the surface of the chest, join the following points:
1.  **Start Point:** 1 cm above the sternal end of the clavicle, roughly 3.5 cm from the median plane.
2.  **Descending Points:** Marked over the upper 6 costal cartilages, running exactly **1.25 cm from the lateral sternal border**.
3.  **Termination Point:** The 6th intercostal space, 1.25 cm from the lateral sternal border (where it bifurcates).

#### Clinical Anatomy
*   **Coronary Artery Bypass Grafting (CABG):** The internal thoracic artery is of immense surgical importance. It is frequently mobilized and its distal cut end is grafted onto a coronary artery (distal to a narrowed or blocked segment) to bypass atherosclerotic lesions. It is the preferred conduit for myocardial revascularization because of its long-term patency and resistance to atherosclerosis.

#### Mnemonic
To easily remember the branches of the Internal Thoracic Artery:
**P**lease **A**llow **M**e **P**izza, **S**ausage & **M**acaroni!
*   **P**erforating arteries
*   **A**nterior intercostal arteries
*   **M**ediastinal branches
*   **P**ericardiophrenic artery
*   **S**uperior epigastric artery (Terminal)
*   **M**usculophrenic artery (Terminal)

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
