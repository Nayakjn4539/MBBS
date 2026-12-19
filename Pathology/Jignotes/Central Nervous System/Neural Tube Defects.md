---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1026
---

# Neural Tube Defects

### Neural Tube Defects (NTDs)

**Definition and Pathogenesis**
Neural tube defects are a group of congenital malformations characterized by the arrest of normal development and incomplete embryologic closure of the brain and spinal cord during the first month of gestation. 

To understand the pathology, it is essential to recall the normal developmental derivatives of the neural tube:
*   **Wall of the neural tube:** Forms the central nervous system tissue.
*   **Hollow lumen:** Forms the ventricles and the spinal cord canal.
*   **Neural crest:** Forms the [[peripheral nervous system]].

**Aetiology and Risk Factors**
*   **Nutritional Deficiency:** NTDs are highly associated with low folate levels (folic acid) in the mother prior to conception.

**Prenatal Diagnosis & Screening**
*   **Biochemical Markers:** Detected during prenatal care by elevated levels of [[Alpha Fetoprotein|alpha-fetoprotein]] (AFP) in both the maternal blood (maternal serum) and the [[amniotic fluid]].

> [!warning] Diagram Alert
> flowchart showing the embryologic failure of neural tube closure leading to elevated alpha-fetoprotein and specific anatomical defects

---

### Major Types of Neural Tube Defects

#### 1. [[Anencephaly]]
*   **Pathology:** Caused by the disruption (failure of closure) of the cranial end of the neural tube.
*   **Morphology:** Characterized by the complete absence of the skull and brain. 
*   **Clinical Presentation:** Leads to a characteristic 'frog-like' appearance of the [[Human Chorionic Gonadotropin|fetus]].

#### 2. [[Neural Tube defects|Spina Bifida]]
*   **Pathology:** Malformations of the vertebral column involving incomplete embryologic closure of one or more of the vertebral arches (a condition known as rachischisis).
*   **Location:** Most frequently occurs in the lumbosacral region.
*   **Associated Features:** The vertebral defect is frequently associated with corresponding defects in the neural tube structures and their coverings.

**Subtypes of Spina Bifida**

| Feature | Spina Bifida Occulta | Spina Bifida Cystica |
| :--- | :--- | :--- |
| **Severity** | The least serious form. | More severe form. |
| **Defect Size** | Small bony defect. | Larger bony defect. |
| **Gross Appearance** | Marked by a small dimple or a hairy pigment mole in the overlying skin. | Presents as a distinct cystic swelling over the affected site. |
| **Involvement of Neural Structures** | No abnormality of the spinal cord and its meninges. | Associated with herniation of the meninges, the spinal cord, or both. |

---

### 🧠 Mnemonic for Neural Tube Defects
To remember the key screening marker and the primary preventive measure for NTDs, remember **AFP**:
*   **A**lpha-fetoprotein (Elevated in maternal serum and amniotic fluid)
*   **F**olate deficiency (Primary risk factor prior to conception)
*   **P**regnancy screening (Detected during prenatal care)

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
