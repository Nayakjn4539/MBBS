---
status: pending
tags: []
subject: Community medicine
topic: Health Planning And Management
up: 622
---

# Two recommendations of Kartar Singh Committee

### **Recommendations of the Kartar Singh Committee (1973)**

The Kartar Singh Committee, officially known as the *"Committee on Multipurpose Workers under Health and Family Planning,"* fundamentally transformed the grassroots healthcare workforce in India. 

Here are the two primary recommendations made by the committee:

**1. <u>Creation of Multipurpose Health Workers (MPW)</u>**
*   **Amalgamation of Cadres:** The committee strongly recommended integrating various unipurpose peripheral workers into a unified cadre of **Multipurpose Health Workers (Male and Female)**.
*   **Role Conversions:** 
    *   Erstwhile Auxiliary Nurse Midwives (ANMs) were converted and re-designated as **Female Health Workers or MPW (F)**.
    *   Basic health workers, malaria surveillance workers, vaccinators, and family planning health assistants were amalgamated into **Male Health Workers or MPW (M)**.
*   **Supervisory Structure:** It was recommended that a male health supervisor should oversee 3 to 4 male health workers. Similarly, existing Lady Health Visitors (LHVs) were to be re-designated as female health supervisors to oversee 4 female health workers.

**2. <u>Restructuring of Population Norms for PHCs and Sub-centers</u>**
*   **PHC Coverage:** One Primary Health Centre (PHC) should be established to cover a population of **50,000**.
*   **Sub-center Division:** Each PHC territory should be divided into **16 sub-centers**, with each sub-center catering to a smaller, manageable population of about **3,000 to 3,500** depending on the topography.
*   **Sub-center Staffing:** To ensure comprehensive primary care delivery, each sub-center must be staffed by a team of **one male and one female health worker**.

***

**Mnemonic to Remember Kartar Singh Committee**
*"**K**artar drove a **M**ulti-**P**urpose **V**ehicle (**MPW**) carrying **50,000** people to **16** different sub-stations!"*
*   **M**ulti-**P**urpose **V**ehicle = **M**ulti-**P**urpose **W**orkers
*   **50,000** = Population per PHC
*   **16** = Sub-centers per PHC

**Public Health Relevance**
Before this committee, rural health programs were vertical and fragmented—a family would be visited by a malaria worker on Monday, a vaccinator on Wednesday, and a family planning assistant on Friday. The Kartar Singh Committee's recommendations birthed the **integrated primary health care delivery system** we use today. By creating the Multipurpose Worker, it ensured that rural populations had a single, reliable point of contact for all basic health, maternal, and sanitation needs, drastically improving community rapport and operational efficiency. 

> [!warning] Diagram Alert
> Flowchart depicting the organizational hierarchy and staffing pattern of PHCs and Sub-centers as recommended by the Kartar Singh Committee, highlighting the supervision of MPWs (Male and Female) by Health Supervisors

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
