---
status: pending
tags: []
subject: Orthopaedics
topic: Pediatric Orthopaedics
up: 152
---

# Klippel-Feil Syndrome

### **Synonyms**
*   Congenital short neck
*   Cervical-vertebral synostosis

### **Definition and Etiology**
*   **Definition:** A condition characterized by the failure of vertebral segmentation, leading to the fusion of cervical vertebrae.
*   **Genetics:** A familial pattern of inheritance is occasionally noted, suggesting a genetic aetiology.

### **Pathology**
*   The primary defect is an error in segmentation during development.
*   This results in **hemivertebrae**, with or without the fusion of vertebrae together.
*   It may present as complete absence (**agenesis**) of one or more vertebrae or errors in segmentation (**dysgenesis**).

### **Associated Anomalies**
Klippel-Feil syndrome is frequently associated with a variety of skeletal and visceral abnormalities.

| System | Associated Defects |
| :--- | :--- |
| **Spine/Neural** | • Hemivertebrae<br>• Posterior arch defects<br>• Cervical meningomyelocele<br>• [[Neural Tube defects\|Spina bifida]] (dysraphism) |
| **Shoulder/Thorax** | • Scapular elevation<br>• Thoracic defects |
| **Visceral** | • Renal abnormalities<br>• Cardiorespiratory system defects |

**Clinical Implications:**
*   Due to the high association of visceral anomalies, patients diagnosed with Klippel-Feil syndrome require a thorough workup involving the renal and cardiorespiratory systems to rule out life-threatening comorbidities.

> [!warning] Diagram Alert
> Illustration of the cervical spine showing fused vertebrae (synostosis) and the characteristic short neck appearance

### **Mnemonic**
To remember the key features and associations of **KFS**:
*   **K**idney and Cardiorespiratory issues
*   **F**used Cervical Vertebrae (Segmentation failure)
*   **S**hort Neck / **S**capular elevation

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
