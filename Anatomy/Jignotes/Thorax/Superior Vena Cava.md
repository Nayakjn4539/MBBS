---
status: pending
tags: []
subject: Anatomy
topic: Thorax
up: 459
---

# Superior Vena Cava

The superior vena cava (SVC) is the second largest vein of the body. It is responsible for draining deoxygenated blood from the head and neck, upper limbs, and the thorax back to the heart.

#### Formation, Course, and Termination
*   **Formation:** It is formed by the union of the right and left brachiocephalic veins.
*   **Origin Level:** It begins behind the lower border of the first right costal cartilage.
*   **Course:** It descends almost vertically within the [[superior mediastinum]] and the [[middle mediastinum]]. 
*   **Termination:** It ends behind the third right costal cartilage, where it opens directly into the [[right atrium]] of the heart.

*Mnemonic for Thoracic Cage Relations:*
To remember the vital landmarks of the superior vena cava and the [[azygos vein]] behind the right costal cartilages, remember **"1, 2, 3"**:
*   **1st** costal cartilage: Superior vena cava **begins**.
*   **2nd** costal cartilage: Azygos vein **ends** (opens into the SVC).
*   **3rd** costal cartilage: Superior vena cava **ends**.

#### Tributaries
The superior vena cava receives blood from several significant sources before terminating in the heart:
1.  **Right and Left Brachiocephalic Veins:** The main forming vessels.
2.  **Azygos Vein:** Arches over the root of the [[right lung]] and opens into the SVC at the level of the second costal cartilage, just before the SVC enters the [[pericardium]].
3.  **Mediastinal and Pericardial Veins:** Several small mediastinal veins and pericardial veins drain directly into the vena cava.

> [!warning] Diagram Alert
> Formation, course, and tributaries of the Superior Vena Cava within the thoracic cavity

#### Embryological Development
The superior vena cava develops from two distinct embryological venous components:

| Part of Superior Vena Cava | Embryological Derivative |
| :--- | :--- |
| **Upper half** (Extrapericardial part) | Caudal part of the right anterior cardinal vein. |
| **Lower half** (Intrapericardial part) | Right common cardinal vein. |

#### Surface Marking
To draw the surface projection of the superior vena cava on the chest wall:
*   Draw two parallel lines **2 cm apart**.
*   Start the lines from the lower border of the right **first costal cartilage** down to the upper border of the **third right costal cartilage**.
*   These lines should overlap the right margin of the [[sternum]].

#### Clinical Anatomy

**Superior Vena Cava Obstruction**
Obstruction of the superior vena cava requires blood to find alternative collateral pathways to return to the heart, typically depending on whether the blockage is above or below the opening of the azygos vein.

| Level of Obstruction | Collateral Venous Return Pathway | Clinical Presentation |
| :--- | :--- | :--- |
| **Above the azygos vein** | Venous blood of the upper body is returned via the azygos vein. Blood from the upper limb routes through communicating veins connecting the [[scapula]] veins with intercostal veins, which then drain into the vena azygos. | Marked dilation of superficial veins on the chest up to the costal margin. |
| **Below the azygos vein** | Blood must return to the heart via the [[inferior vena cava]] (IVC). The backflow pathway is extensive: brachiocephalic veins → subclavian veins → axillary veins → lateral thoracic veins → thoracoepigastric veins → superficial epigastric veins → great saphenous veins → femoral veins → common iliac veins → IVC → right atrium. | Extensive superficial vein engorgement across the anterior thoracic and abdominal walls (from chest down to the groin). |

> [!warning] Diagram Alert
> Collateral venous circulation in Superior Vena Cava obstruction above and below the azygos vein

**Mediastinal Syndrome**
*   Compression of the superior vena cava by a tumor (such as bronchogenic carcinoma or enlarged mediastinal lymph nodes in Hodgkin's disease) causes mediastinal syndrome.
*   **Presentation:** This produces pronounced engorgement of veins in the upper half of the body, accompanied by dyspnea and dysphagia depending on other compressed structures. Because veins expand enormously under increased blood flow, a tumor in the superior mediastinum tends to project into the right side due to the "dead space" created by these highly expandable venous structures.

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
