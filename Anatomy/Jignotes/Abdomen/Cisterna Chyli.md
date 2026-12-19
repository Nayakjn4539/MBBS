---
status: pending
tags: []
subject: Anatomy
topic: Abdomen
up: 600
---

# Cisterna Chyli

> [!warning] Diagram Alert
> anatomical location and tributaries of the cisterna chyli on the posterior abdominal wall

The **cisterna chyli** is the largest lymphatic sac in the human body. It serves as a dilated collecting reservoir for lymph and fat-rich chyle gathered from the abdomen, pelvis, and lower extremities before it is transported upwards into the systemic venous circulation. 

#### Location and Relations
*   **Anatomical Position:** It is situated deeply within the retroperitoneum on the **posterior abdominal wall**.
*   **Vertebral Level:** It typically lies in front of the bodies of the first two lumbar vertebrae (**L1 and L2**), positioned just to the right side of the abdominal aorta.
*   **Superior Relation:** It is located immediately below the thoracoabdominal diaphragm. 

#### Tributaries (Inputs)
The cisterna chyli is formed by the convergence of several major lymphatic trunks that drain the lower half of the body:
1.  **Right and Left lumbar trunks:** 
    *   These transport lymph from the lower limbs, pelvic walls, pelvic viscera, kidneys, suprarenal glands, gonads (testes or ovaries), and the deeper muscular layers of the abdominal wall.
2.  **intestinal trunks:**
    *   These transport chyle (milky, lipid-rich lymph absorbed from the diet) from the stomach, intestines, pancreas, spleen, and the anteroinferior portion of the liver.

#### Continuation (Output)
*   At its superior aspect (around the lower border of the L1 vertebra), the cisterna chyli gradually narrows and continues cranially as the **[[thoracic duct]]**.
*   The thoracic duct exits the abdominal cavity and enters the thorax by passing through the **aortic opening** of the diaphragm alongside the descending aorta and azygos vein.

#### Clinical Anatomy
| Clinical Aspect | Description |
| :--- | :--- |
| **Chylous Leakage** | Surgical trauma (e.g., during retroperitoneal lymph node dissection or aortic surgery), penetrating injuries, or neoplastic obstruction can rupture the cisterna chyli, leading to a leakage of milky lymphatic fluid into the peritoneal cavity (chylous ascites). |
| **Postural and Respiratory Effects** | The size and distension of the cisterna chyli dynamically change depending on the patient's posture and the respiratory cycle, as diaphragmatic contraction alters intra-abdominal pressure to help pump lymph upward. |

#### Mnemonic
To quickly remember the major lymphatic trunks that empty into the cisterna chyli, just think of the word **LIP**:
*   **L**umbar trunks (Right and Left)
*   **I**ntestinal trunks
*   **P**ool together in the cisterna chyli!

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
