---
status: pending
tags: []
subject: Anatomy
topic: Abdomen
up: 564
---

# Transumbilical Plane

The **transumbilical plane** is an important horizontal (transverse) reference plane used in surface anatomy to navigate the anterior abdominal wall and locate underlying abdominal viscera. 

#### Location and Vertebral Level
*   **Surface Landmark:** It passes horizontally through the [[umbilicus]] (belly button).
*   **Vertebral Level:** In a healthy, supine adult, the transumbilical plane typically lies at the level of the **L4 vertebral body** or the intervertebral disc between **L3 and L4**. 
*   *Note:* The exact level can vary depending on age, sex, posture, body habitus (obesity), and the degree of abdominal distension.

#### Division of the Abdomen
While the abdomen is commonly divided into nine regions for detailed anatomical study, an alternative and widely used clinical system divides the abdomen into **four quadrants**. 
*   The **transumbilical plane** intersects perpendicularly with the vertical median plane at the umbilicus.
*   This intersection divides the abdominal cavity into the:
    1.  **Right Upper Quadrant (RUQ)**
    2.  **Left Upper Quadrant (LUQ)**
    3.  **Right Lower Quadrant (RLQ)**
    4.  **Left Lower Quadrant (LLQ)**

> [!warning] Diagram Alert
> division of the abdomen into four quadrants using the transumbilical and median planes

#### Anatomical Significance (The Watershed Line)
The transumbilical plane acts as a critical **"watershed line"** for both venous and lymphatic drainage of the anterior abdominal wall.

| Structure | Above the Transumbilical Plane | Below the Transumbilical Plane |
| :--- | :--- | :--- |
| **Venous Drainage** | Blood flows *upwards* into the superior vena cava system (via the axillary and lateral thoracic veins). | Blood flows *downwards* into the inferior vena cava system (via the superficial epigastric veins). |
| **Lymphatic Drainage** | Lymph drains *upwards* into the **axillary lymph nodes**. | Lymph drains *downwards* into the **superficial inguinal lymph nodes**. |

#### Clinical and Neurological Importance
*   **Dermatome:** The skin overlying the transumbilical plane is innervated by the T10 spinal segment. 
    *   *Mnemonic:* T-**10** is at the level of the belly but-**TEN**.
*   **Referred Pain (Appendicitis):** Visceral pain fibers from midgut derivatives (such as the vermiform appendix) travel via the lesser splanchnic nerve to the T10 spinal segment. Because the somatic sensory fibers from the skin around the umbilicus also enter at T10, the brain misinterprets the early visceral pain of acute appendicitis as poorly localized somatic pain radiating around the transumbilical plane.
*   **Portosystemic anastomosis:** The umbilicus is a major site where the portal venous system (via paraumbilical veins) anastomoses with the systemic venous system (via superior and inferior epigastric veins). In cases of portal hypertension (e.g., due to liver cirrhosis), these veins become grossly engorged and dilate, radiating outward from the transumbilical plane to form a clinical sign known as ***caput medusae***.
*   **Laparoscopic Access:** The umbilicus and the immediate surrounding transumbilical plane serve as the most common site for inserting the primary trocar to establish a pneumoperitoneum in laparoscopic abdominal surgeries, as the tissues are relatively thin and devoid of major blood vessels at the midline (linea alba).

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
