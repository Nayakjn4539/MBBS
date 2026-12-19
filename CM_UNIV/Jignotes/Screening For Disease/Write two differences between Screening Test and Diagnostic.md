---
status: pending
tags: []
subject: Community medicine
topic: Screening For Disease
up: 111
---

# Write two differences between Screening Test and Diagnostic

### **Differences Between Screening Test and Diagnostic Test**

While you only need two differences for a short answer, understanding the complete contrast is crucial for public health application. Here are the two most fundamental differences, followed by a comprehensive table for your exams. 

**1. Target Population and Initiative**
*   <u>**Screening Tests**</u> are applied to **groups or populations** of *apparently healthy* individuals. The initiative usually comes from the investigator or health agency providing care (e.g., a mass health camp).
*   <u>**Diagnostic Tests**</u> are applied to **single individuals** who are already *sick or have specific indications/complaints*. The initiative comes directly from the patient presenting with a problem to a clinic.

**2. Accuracy and Basis for Treatment**
*   <u>**Screening Tests**</u> rely on a single criterion or arbitrary cut-off point, making them relatively less accurate. Because of this, they *cannot* be used as a definitive basis for initiating medical treatment.
*   <u>**Diagnostic Tests**</u> evaluate a comprehensive combination of signs, symptoms, and laboratory findings. They are highly accurate and serve as a definitive basis for starting treatment.

---

### **Comparative Summary Table**

| Feature | Screening Test | Diagnostic Test |
| :--- | :--- | :--- |
| **Target Subject** | Apparently healthy individuals | Sick individuals or cases with signs/symptoms |
| **Application** | Applied to groups or entire populations | Applied to single individuals |
| **Test Results** | Arbitrary and final | Not final, modifiable in light of new clinical evidence |
| **Evaluation Basis** | Based on one criterion or cut-off point | Based on a combination of signs, symptoms, and lab findings |
| **Accuracy** | Relatively less accurate / inaccurate | Highly accurate |
| **Cost & Time** | Relatively cheaper and rapid | Expensive and time-consuming |
| **Basis for Treatment**| Cannot be used as a basis for treatment | Used as a definitive basis for treatment |
| **Initiative** | Comes from the investigator or health agency | Comes from the patient with a clinical complaint |

---

### **Mnemonic to Remember**
To remember the key differences for your exams, use this funny mnemonic: **SAD COP**! 🚔 *(The SAD COP stops the disease before it escapes!)*

*   **S**ubjects: Healthy groups (Screening) vs. Sick individuals (Diagnostic)
*   **A**ccuracy: Less accurate (Screening) vs. Highly accurate (Diagnostic)
*   **D**ecision for Treatment: Cannot base treatment on it (Screening) vs. Basis for treatment (Diagnostic)
*   **C**ost & Time: Cheaper & rapid (Screening) vs. Expensive & slow (Diagnostic)
*   **O**ne criterion: Single cut-off (Screening) vs. Multiple clinical findings (Diagnostic)
*   **P**rompt / Initiative: Investigator/Program prompt (Screening) vs. Patient's complaint prompt (Diagnostic)

---

### **Clinical Relevance**
In community medicine, screening tests are used to cast a wide, rapid, and inexpensive net to catch *suspected* hidden disease in a population. For example, performing a **Pap Smear** or **Visual Inspection with Acetic Acid (VIA)** on asymptomatic, healthy women to screen for cervical cancer. 

Because screening tests are less accurate and yield false positives, anyone who screens positive *must* subsequently undergo a more accurate, expensive, and time-consuming diagnostic test (e.g., a **Colposcopy-directed Biopsy**). Only the diagnostic test definitively confirms the disease and authorizes the physician to subject the patient to rigorous treatments like surgery or chemotherapy. 

> [!warning] Diagram Alert
> A flowchart demonstrating the pathway starting from Population -> Screening Test (Applied to healthy groups rapidly) -> Positive Result -> Diagnostic Test (Applied to the individual for confirmation) -> Definitive Treatment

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
