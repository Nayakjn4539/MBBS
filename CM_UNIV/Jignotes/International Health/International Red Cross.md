---
status: Exam2
tags: []
subject: Community medicine
topic: International Health
up: 634
---

# International Red Cross

**History and Origin**
*   **Founder:** Henry Dunant, a Swiss businessman. 
*   **Inspiration:** Appalled by the severe neglect of thousands of wounded and dying soldiers at the Battle of Solferino in North Italy in 1859, Dunant recruited local volunteers to provide relief without distinction of nationality.
*   **First Geneva Convention (1864):** Led to a treaty for the relief of wounded and sick armies, establishing the **International Committee of the Red Cross (ICRC)** as an independent and neutral institution.
*   **League of Red Cross Societies:** Created in 1919 with its headquarters in Geneva, it coordinates the work of national societies, which now number more than 90 globally.
*   **Core Nature:** It is a non-political, non-official, international humanitarian organization devoted to serving mankind during peace and war.

---

### **Indian Red Cross Society**
The Indian Red Cross Society was established by an Act of the Indian Legislature in 1920. It functions as an auxiliary of the country’s health services and has a vast network of over 400 branches all over India.

**Three Primary Objectives:**
1.  Improvement of health.
2.  Prevention of disease.
3.  Mitigation of suffering.

---

### **Major Roles and Activities**

**1. Disaster Relief Work**
*   Mobilizes all its resources immediately during natural or man-made disasters such as earthquakes, floods, droughts, famines, and epidemics.
*   Distributes essential relief materials including milk powder, medicines, vitamin tablets, clothes, and blankets to affected victims.

**2. Services for the Armed Forces**
*   Cares for sick and wounded members of the armed forces.
*   Provides military hospitals with comfort goods, newspapers, periodicals, and musical instruments.
*   Runs the **Red Cross Home at Bangalore**, a pioneer institution in Asia designed exclusively for permanently disabled ex-servicemen.

**3. Maternal and Child Welfare (MCH) Services**
*   Directly administers or affiliates a large number of MCH centers across the country.
*   Features a dedicated Bureau of Maternity and Child Welfare that provides technical advice and financial aid to establish model MCH centers.

**4. Blood Bank and First Aid**
*   Actively promotes voluntary blood donation and maintains a vast network of 51 blood banks operating in 11 states.
*   Through the allied **St. John Ambulance Association**, it has successfully trained lakhs of men and women in first aid, home nursing, and related paramedical subjects.

**5. Family Planning**
*   Actively runs family planning clinics in multiple states across India.

**6. Junior Red Cross**
*   One of the most active youth sections of the society.
*   Provides opportunities for young boys and girls to engage in village upliftment, first aid, anti-epidemic work, and the building of international fraternity and friendliness.

---

### **Mnemonic to Remember Functions**
To remember the core activities of the Red Cross, remember the funny phrase: **"MAD B.F."** *(My Angry Dog Bites Friends!)*
*   **M** – **M**aternal & Child Welfare Services
*   **A** – **A**rmed Forces & War Veterans support
*   **D** – **D**isaster Relief Services
*   **B** – **B**lood Banks & First aid
*   **F** – **F**amily Planning & Fraternity (Junior Red Cross)

---

### **Clinical & Public Health Relevance**
*   The Red Cross is the backbone of mass casualty and trauma management during both civil emergencies and wars. 
*   Their massive infrastructure for blood banking is heavily relied upon by tertiary care hospitals for emergency transfusions, obstetric hemorrhages, and routine surgical operations.

> [!warning] Diagram Alert
> Flowchart illustrating the organizational hierarchy of the Red Cross Movement starting from the ICRC at the top, branching out to the League of Red Cross Societies, National Societies (like Indian Red Cross), and culminating in specific functional wings like the Junior Red Cross and St. John Ambulance Association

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
