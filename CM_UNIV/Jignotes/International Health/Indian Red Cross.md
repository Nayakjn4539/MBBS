---
status: Exam2
tags: []
subject: Community medicine
topic: International Health
up: 629
---

# Indian Red Cross

# Indian Red Cross Society (IRCS)

### **Overview**
The **Indian Red Cross Society** is a prominent, non-political, non-official voluntary health agency dedicated to the service of mankind in both peace and war. 
*   **Establishment:** It was established by an Act of the Indian Legislature in **1920**.
*   **Network:** It operates a vast network of over **400 branches** across the country.
*   **Core Inspiration:** The global Red Cross movement was founded by **Henry Dunant** (a Swiss businessman) following the Battle of Solferino in 1859.

---

### **Primary Objectives**
The IRCS was founded with **three fundamental objectives**:
1.  <u>Improvement of health</u>
2.  <u>Prevention of disease</u>
3.  <u>Mitigation of suffering</u>

---

### **Major Activities and Functions**

To remember the diverse functions of the Indian Red Cross, use this funny and easy mnemonic:
**Mnemonic:** **"<u>J</u>ust <u>F</u>or <u>M</u>aking <u>B</u>ad <u>D</u>isasters <u>A</u>way"**

| Mnemonic Letter | Core Function | Description & Key Points |
| :--- | :--- | :--- |
| **<u>J</u>**ust | **<u>J</u>unior Red Cross** | One of the most active sections of the society, providing opportunities for lakhs of boys and girls. Promotes village upliftment, anti-epidemic work, first aid, and international friendliness among the youth. |
| **<u>F</u>**or | **<u>F</u>amily Planning** | Several state branches run and manage family planning clinics to promote population stabilization. |
| **<u>M</u>**aking | **<u>M</u>aternal & Child Welfare** | Administers and affiliates a large number of MCH centers across India. A dedicated *Bureau of Maternity and Child Welfare* provides technical advice and financial aid to establish model centers. |
| **<u>B</u>**ad | **<u>B</u>lood Bank & First Aid** | Runs a network of **51 blood banks** across 11 states and heavily promotes voluntary blood donation. The allied *St. John Ambulance Association* trains millions in first aid and home nursing. |
| **<u>D</u>**isasters | **<u>D</u>isaster Relief** | Immediately mobilizes resources during earthquakes, floods, droughts, famines, and epidemics. Distributes crucial survival items like milk powder, medicines, vitamin tablets, and blankets. |
| **<u>A</u>**way | **<u>A</u>rmed Forces Support** | During peacetime, provides military hospitals with amenities like newspapers, periodicals, and musical instruments. Runs the **Red Cross Home at Bangalore** for permanently disabled ex-servicemen, which is a pioneer institution in Asia. |

> [!warning] Diagram Alert
> A star-shaped flowchart with "Indian Red Cross Society" in the center, branching out into its 6 core functional areas: Disaster Relief, Armed Forces, MCH Services, Family Planning, Blood Bank & First Aid, and Junior Red Cross

---

### **Public Health & Clinical Relevance**
*   **Disaster Management Integration:** The Indian Red Cross Society acts as a crucial supplementary pillar to government efforts during mass casualties and natural calamities. Because they have a ready and sufficient infrastructure, they can deploy relief and medical units in the shortest possible time when state mechanisms are overwhelmed.
*   **Transfusion Medicine:** Their extensive blood bank network provides a lifeline for critical clinical settings, maternal hemorrhages, and trauma care, ensuring safe and voluntary blood donation drives across the nation.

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
