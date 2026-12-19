---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 347
---

# Write any two objectives of post natal care

### **Objectives of Post-natal (Postpartal) Care**

Although examinations may ask for just two, it is crucial to know all the core objectives of postnatal care for a comprehensive clinical understanding. 

<u>**The Two Primary Objectives:**</u>
1. **To prevent complications of the postpartal period:** This includes early detection and prompt management of life-threatening conditions such as puerperal sepsis, thrombophlebitis, and secondary hemorrhage.
2. **To provide care for the rapid restoration of the mother to optimum health:** This encompasses the physical, psychological, and social recovery of the mother.

<u>**Other Essential Objectives:**</u>
3. **To check the adequacy of breast-feeding:** Ensuring proper latching, promoting exclusive breastfeeding, and managing lactation issues like sore nipples or mastitis.
4. **To provide family planning services:** Motivating mothers to adopt suitable methods for spacing the next birth or for limiting family size (e.g., Postpartum IUCD, barrier methods).
5. **To provide basic health education to the mother/family:** Covering personal and environmental hygiene, infant feeding, birth registration, and recognizing danger signs.

---

### **Summary Table of Post-natal Objectives**

| **Objective Focus** | **Key Interventions & Clinical Goals** |
| :--- | :--- |
| **1. Complications** | Early detection of foul-smelling lochia, severe abdominal pain, and excessive bleeding. |
| **2. Health Restoration** | Routine physical exams, treating postpartum anemia (IFA tablets), ensuring rest, and providing psychological support. |
| **3. Breast-feeding** | Ensuring early initiation and exclusive breastfeeding up to 6 months. |
| **4. Family Planning** | Providing options like IUCDs or conventional contraceptives before the resumption of menstruation. |
| **5. Health Education** | Educating on newborn care, immunization schedules, and maternal nutrition. |

---

### **Memory Aid (Mnemonic)**

To easily remember the 5 core objectives of postnatal care, just remember:
**"<u>F</u>unny <u>B</u>abies <u>R</u>equire <u>E</u>xtra <u>C</u>are!"**

*   **F** - **F**amily planning services
*   **B** - **B**reast-feeding adequacy
*   **R** - **R**estoration to optimum health
*   **E** - **E**ducation (Health education to the family)
*   **C** - **C**omplications prevention

---

### **Clinical Relevance**
*   *Maternal Mortality:* Postpartum Hemorrhage (PPH) and Puerperal Sepsis are among the leading direct causes of maternal mortality in developing nations. Effective postnatal care enables the prompt diagnosis of a sub-involuted uterus or retained placenta, which is absolutely life-saving.
*   *Maternal Depletion Syndrome:* Providing *postpartum family planning (PPFP)* during these visits is the most effective way to prevent closely spaced pregnancies. Short birth intervals severely deplete maternal iron stores, increasing the risk of low birth weight (LBW) and infant mortality in subsequent pregnancies.

> [!warning] Diagram Alert
> Flowchart illustrating the timeline of postnatal visits (Day 0, Day 3, Day 7, Day 42) mapping out the specific clinical assessments for both the mother and the newborn at each interval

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
