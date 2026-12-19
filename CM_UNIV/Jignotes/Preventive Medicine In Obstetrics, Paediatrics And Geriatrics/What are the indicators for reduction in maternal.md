---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 351
---

# What are the indicators for reduction in maternal

### **Reduction of Maternal Mortality Ratio (MMR) under Sustainable Development Goals (SDGs)**

The Sustainable Development Goals (SDGs) address maternal health under **Goal 3**, which aims to *"Ensure healthy lives and promote well-being for all at all ages"*. 

#### **The Core Target (Target 3.1)**
*   **Target:** By **2030**, reduce the global maternal mortality ratio to **< 70 per 100,000 live births**.

#### **The Official Indicators**
To monitor and track the progress of Target 3.1, the United Nations has established two specific indicators:

| Indicator Code | Name of the Indicator | Type of Indicator | Description |
| :--- | :--- | :--- | :--- |
| **3.1.1** | **Maternal Mortality Ratio (MMR)** | *Impact Indicator* | Number of maternal deaths per 100,000 live births. |
| **3.1.2** | **Skilled Birth Attendance** | *Coverage Indicator* | Proportion of births attended by skilled health personnel (doctors, nurses, or trained midwives). |

---

#### **Mnemonic to Remember Target 3.1 Indicators**
**"MAMA'S"**
*   **M** - **M**aternal deaths per 100,000 live births (Indicator 3.1.1).
*   **A** - **A**im is < 70 by 2030. 
*   **M** - **M**easured continuously.
*   **A** - **A**ttended by...
*   **S** - **S**killed health personnel (Indicator 3.1.2).

---

#### **Clinical & Public Health Relevance**
*   **The Link Between the Indicators:** The majority of maternal deaths globally and in India are caused by direct obstetric complications such as *postpartum hemorrhage (PPH)*, *puerperal sepsis*, and *eclampsia*, which usually occur during delivery or in the immediate postpartum period. 
*   **Why Skilled Attendance Matters:** Increasing the proportion of births attended by skilled personnel (Indicator 3.1.2) ensures safe, clean delivery practices and the immediate, correct management or prompt referral of life-threatening obstetric emergencies. This coverage directly drives down the overall Maternal Mortality Ratio (Indicator 3.1.1). 
*   **Monitoring in India:** These indicators are meticulously tracked through the *Sample Registration System (SRS)* using enhanced verbal autopsies (RHIME) and the *National Family Health Survey (NFHS)*.

> [!warning] Diagram Alert
> A flowchart illustrating the cause-and-effect relationship where increased Skilled Birth Attendance (Coverage Indicator 3.1.2) leads to early detection and management of PPH/Sepsis/Eclampsia, ultimately resulting in a decreased Maternal Mortality Ratio (Impact Indicator 3.1.1)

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
