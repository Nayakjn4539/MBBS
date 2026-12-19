---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 325
---

# Define ‘Partograph”. What are the applications of partograph

*(Note: The detailed definition and specific clinical applications of the partograph provided below include information from outside the provided sources, which you may want to independently verify. The provided sources primarily highlight its use as an essential component of intranatal care.)*

### **<u>Definition of Partograph</u>**

A **partograph** (or partogram) is a simple, inexpensive graphical record used to continuously monitor the progress of labor and the condition of both the mother and the fetus against time. 

> [!warning] Diagram Alert
> A standard WHO partograph chart illustrating the cervical dilation plot with "Alert" and "Action" lines, alongside fetal heart rate, uterine contractions, and maternal vital sign sections

### **<u>Applications of Partograph</u>**

*   **Essential Intranatal Care:** It is a mandatory tool used by healthcare workers (such as ANMs at sub-centers) to systematically manage labor and identify danger signs during the delivery process.
*   **Tracking the Progress of Labor:** It visually plots cervical dilation and fetal head descent over time. The chart utilizes an **alert line** and an **action line** to visually indicate if labor is progressing at a normal rate.
*   **Early Detection of Obstructed/Prolonged Labor:** If the plotted cervical dilation crosses the alert or action line, it immediately flags that labor is delayed, allowing for prompt intervention before complications arise.
*   **Fetal Well-being Monitoring:** It tracks vital fetal parameters, including the Fetal Heart Rate (FHR), the state of the amniotic membranes, the color of the liquor (to detect meconium staining), and the molding of the fetal skull.
*   **Maternal Well-being Monitoring:** It systematically records maternal vital signs (blood pressure, pulse, and temperature), uterine contractions (frequency and duration), and urine parameters (volume, proteins, ketones).
*   **Timely Referral and Decision Making:** It serves as an objective guide for primary care workers to decide exactly when to refer a pregnant woman to a First Referral Unit (FRU) or higher center.
*   **Standardized Record Keeping:** It acts as a single-sheet, uniform medical record that ensures seamless handover of the patient between different shifts of healthcare staff.

### **<u>Mnemonic for Partograph Applications</u>**

Remember the word **CHART** to recall its uses:
*   **C** - **C**ervical dilation tracking (detects prolonged labor).
*   **H** - **H**ealth of mother and fetus monitored continuously.
*   **A** - **A**lert and Action lines guide clinical decisions.
*   **R** - **R**eferral timing (shows exactly when to transfer the patient).
*   **T** - **T**ool for essential intranatal care.

### **<u>Clinical Relevance</u>**
The routine use of a partograph is a highly effective, low-cost intervention that significantly reduces maternal and perinatal morbidity and mortality. By visualizing the labor process, it prevents devastating complications like uterine rupture, obstetric fistulae, and severe postpartum hemorrhage by ensuring that obstructed labor is diagnosed *before* catastrophic events occur.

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
