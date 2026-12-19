---
status: pending
tags: []
subject: Community medicine
topic: Health Planning And Management
up: 621
---

# What are the recommendations of Bhore committee

# **Bhore Committee (1946) Recommendations**

The **Bhore Committee**, officially known as the ***Health Survey and Development Committee***, was appointed by the Government of India in 1943 under the chairmanship of Sir Joseph Bhore. Its landmark report, submitted in 1946, laid the foundational blueprint for the modern public health and healthcare delivery system in India. 

### **1. Core Philosophies and Concepts**
*   **Comprehensive Health Care:** The committee was the first to coin the term *"comprehensive health care"*, which meant providing integrated preventive, curative, and promotive health services from *"womb to tomb"*.
*   **Integration of Services:** A strong emphasis was laid on the complete integration of curative and preventive medicine at all administrative levels.
*   **Target Population:** Services must be placed as close to the people as possible, available to all irrespective of their ability to pay, and specifically look after the vulnerable and weaker sections of the community.

### **2. Two-Tiered Action Plan**
To implement these concepts, the committee proposed two major plans: a **Short-term program** (to be achieved in 10 years) and a **Long-term program** (to be achieved in 30–40 years).

| Feature | Short-Term Program (10-Year Plan) | Long-Term Program (*"3 Million Plan"*) |
| :--- | :--- | :--- |
| **Primary Level** | **1 Primary Health Centre (PHC)** per **40,000 population**. | **Primary Health Units** with **75-bedded hospitals** per **10,000–20,000 population**. |
| **Beds at PHC** | **30 beds** per PHC. | 75 beds. |
| **Subcentres** | 3 subcentres per PHC. | - |
| **Secondary Level** | Secondary health unit for each subdivision. | **Secondary health units** with **650-bedded hospitals** (serving about 30 Primary units). |
| **Tertiary/District Level**| Strengthening of existing district hospitals. | **District health units** with **2,500 beds** covering 10 to 30 lakh (1-3 million) population. |
| **Medical Staff at PHC** | **2 Medical Officers**, 4 public health nurses, 1 nurse, 4 midwives, 4 trained dais, 2 sanitary inspectors, 2 health assistants, 1 pharmacist, and 15 class IV employees. | Expanded specialized staffing corresponding to a 75-bed facility. |

> [!warning] Diagram Alert
> Flowchart depicting the 3-tier organizational structure of the '3 Million Plan', showing the referral linkage from 75-bed Primary Units to 650-bed Secondary Units, culminating at the 2,500-bed District Health Unit

### **3. Medical Education Reforms**
*   **"Social Physicians":** The committee recognized that doctors need to understand the social context of diseases. They recommended preparing *"Social Physicians"*.
*   **PSM Training:** To achieve this, they mandated a **3-month training program** in Preventive and Social Medicine (PSM) for all medical students. 

### **4. Administrative Recommendations**
*   **Unified Authority:** Setting up a unified health authority in each district.
*   **Single Administration:** Recommended that medical and public health organizations should be merged at all levels, operating under a **single administrative officer** for both curative and preventive departments.
*   **Health Secretary:** Suggested that the Director of Health Services should also hold the position of Secretary to the State Government to streamline administration.

---

### **💡 Memory Aid (Mnemonic)**
To remember the core contributions of the Bhore Committee, just remember **B-H-O-R-E**:

*   **B** - **B**asic integration of preventive & curative medicine.
*   **H** - **H**ealth Survey & Development Committee (its official name).
*   **O** - **O**rganized into Short-term and Long-term (*3 Million Plan*).
*   **R** - **R**eforms in medical education (3 months PSM training).
*   **E** - **E**ngineering a new breed of ***"Social Physicians"***.

### **🏥 Public Health Relevance**
The Bhore Committee is the most universally cited committee in Indian public health history. It was remarkably visionary—it laid down the foundational framework of **Primary Health Centres (PHCs)** that still exist in India today. Furthermore, its foresight into creating "Social Physicians" successfully cemented *Community Medicine* as an indispensable clinical department in medical education.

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
