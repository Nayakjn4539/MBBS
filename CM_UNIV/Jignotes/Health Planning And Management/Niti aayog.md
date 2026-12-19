---
status: Exam2
tags: []
subject: Community medicine
topic: Health Planning And Management
up: 624
---

# Niti aayog

### **NITI Aayog: National Institution for Transforming India**

**NITI Aayog** is the premier policy "think-tank" of the Government of India, providing both directional and strategic inputs into the nation's development process. 

#### **Key Highlights**
*   **Establishment Date:** 1st January 2015.
*   **Replaced:** The erstwhile Planning Commission (Yojana Aayog), which was set up in 1950.
*   **Chairperson:** The Prime Minister of India.
*   **Core Philosophy:** To foster ***Cooperative Federalism*** through structured support initiatives and mechanisms with the States on a continuous basis, recognizing that "strong States make a strong nation".

> [!warning] Diagram Alert
> A flowchart showing the transition from the top-down Planning Commission to the collaborative, state-inclusive NITI Aayog structure

---

#### **Core Functions and Mandates**
1.  **Strategic "Think-Tank":** Provides relevant strategic and technical advice across the spectrum of key elements of policy to both central and state governments.
2.  **Monitoring and Evaluation:** Actively monitors and evaluates the implementation of national programmes and initiatives.
3.  **Technology and Capacity Building:** Focuses heavily on technology upgradation and capacity building for effective healthcare and administrative delivery.
4.  **Resource Assessment:** Makes assessments of the material, capital, and human resources of the country and formulates plans for their most effective and balanced utilization.

#### **Planning Commission vs. NITI Aayog**
| Feature | Planning Commission (Past) | NITI Aayog (Present) |
| :--- | :--- | :--- |
| **Approach** | Top-down, centralized planning | Bottom-up, collaborative approach |
| **State Involvement** | Center-to-state *one-way flow* of policy | Genuine and *continuing partnership* with states |
| **Role** | Determined Annual Plans & transferred Plan funds to State Govts | Acts as an advisory think-tank with strategic inputs |

---

### **Public Health & Clinical Relevance**

NITI Aayog plays a crucial role in shaping India's health planning and management landscape:
*   **Health Index of India:** NITI Aayog formulated a weighted composite *Health Index* to measure, rank, and compare the health performance of all states and Union Territories. This index is based on:
    *   <u>Health Outcomes</u> (70% weightage): e.g., Neonatal Mortality Rate (NNMR), Under-5 Mortality Rate (U5MR), Total Fertility Rate (TFR), Sex ratio at birth.
    *   <u>Governance and Information</u> (12% weightage): e.g., Data integrity, average occupancy of key health officers.
    *   <u>Key Inputs and Processes</u> (18% weightage): e.g., Vacant healthcare provider positions, functional 24x7 PHCs, birth registration levels.
*   **Three Year Action Agenda (2017-18 to 2019-20):** Departed from the traditional Five-Year Plans, setting ambitious, short-term health goals such as reducing Infant Mortality Rate (IMR) to 30/1000, Under-5 Mortality to 38/1000, and eliminating diseases like Kala-azar and Lymphatic Filariasis by 2020.

---

### **Mnemonic to Remember NITI Aayog's Role**
Think of the funny phrase: **"NITI Aayog loves to drink C-TEA!"**
*(Because a think-tank needs a lot of tea to come up with great ideas!)*

*   **C** - **C**ooperative Federalism (State partnership)
*   **T** - **T**hink-Tank for the Government
*   **E** - **E**valuation and Monitoring of programs
*   **A** - **A**dvice (Strategic and Technical)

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
