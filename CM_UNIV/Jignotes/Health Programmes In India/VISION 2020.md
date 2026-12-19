---
status: pending
tags: []
subject: Community medicine
topic: Health Programmes In India
up: 244
---

# VISION 2020

# VISION 2020: The Right to Sight

**VISION 2020: The Right to Sight** is a global initiative launched by the **World Health Organization (WHO)** alongside an International Partnership Committee and NGOs to reduce and eliminate avoidable (preventable and curable) blindness globally by the year 2020. 

### 🎯 Core Aims and Targets
*   **Primary Goal:** To assist member countries in developing sustainable systems to eliminate avoidable blindness.
*   **Global Target:** To reduce the projected 75 million blind people globally by the year 2020 down to a target of **25 million**.
*   **Prevalence Target:** To ultimately reduce the global blindness prevalence to <u>less than 0.5%</u> in all countries, or less than 1% in any single country.
*   **Phasing:** The initiative was designed to be implemented as *four consecutive five-year plans* starting in the years 2000, 2005, 2010, and 2015.
*   **Fundamental Principle:** It recognizes sight as a **fundamental human right**.

### 🦠 Target Diseases: Global vs. India
While all participating countries are committed to a minimum global program, countries can expand their targets based on local epidemiological needs.

| Global VISION 2020 (5 Diseases) | Indian VISION 2020 (7 Diseases) |
| :--- | :--- |
| 1. Cataract | 1. Cataract |
| 2. Refractive errors & Low vision | 2. Refractive errors & Low vision |
| 3. Avoidable Childhood blindness | 3. Childhood blindness |
| 4. Trachoma | 4. Trachoma (Focal) |
| 5. Onchocerciasis (*River Blindness*) | 5. **Glaucoma** |
| | 6. **Diabetic Retinopathy** |
| | 7. **Corneal Blindness** |
*(Table based on epidemiological targets)*

> **💡 Funny Mnemonic for Indian Target Diseases:**
> **<u>C</u>razy <u>R</u>ats <u>C</u>an <u>T</u>each <u>G</u>oats <u>D</u>ancing <u>C</u>atchily!**
> *   **C**ataract
> *   **R**efractive errors & low vision
> *   **C**hildhood blindness
> *   **T**rachoma
> *   **G**laucoma
> *   **D**iabetic Retinopathy
> *   **C**orneal Blindness

### 🛠️ Basic Strategies
The VISION 2020 framework focuses on <u>five essential strategies</u> to ensure comprehensive eye care delivery:
1.  **Disease Prevention and Control:** Setting up strategies and targets for the control of blinding diseases.
2.  **Training of Personnel:** Planning human resource needs and focusing on comprehensive capacity development.
3.  **Infrastructure Development:** Strengthening the existing eye care infrastructure at various levels of the health system.
4.  **Appropriate Technology:** Utilizing affordable, scientifically sound, and appropriate medical technologies.
5.  **Mobilization of Resources:** Ensuring dedicated funding and intersectoral collaboration.

### 🏛️ Proposed Four-Tier Healthcare Structure in India
To ensure maximum population coverage, VISION 2020 proposed a highly structured, pyramid-like 4-tier model for eye care delivery:

> [!warning] Diagram Alert
> A pyramid diagram illustrating the 4-tier proposed healthcare structure of VISION 2020 showing Vision Centres at the primary level (base), Service Centres at the secondary level, Training Centres at the tertiary level, and Centres of Excellence at the apex.

| Level | Facility | Target Quantity | Population Norm | Key Functions |
| :--- | :--- | :--- | :--- | :--- |
| **Apex** | **Centres of Excellence** | 20 | 1 per 50 million | Professional leadership, strategy development, Continuing Medical Education (CME), laying standards, quality assurance, and research. |
| **Tertiary** | **Training Centres** | 200 | 1 per 5 million | Tertiary eye care (including retinal surgery, corneal transplantation, and glaucoma surgery), training, and CME. |
| **Secondary** | **Service Centres** | 2,000 | 1 per 500,000 | Cataract surgery, other common eye surgeries, facilities for refraction, and referral services. |
| **Primary** | **Vision Centres** | 20,000 | 1 per 50,000 | Refraction and prescription of glasses, primary eye care, school eye screening programmes, screening, and referral services. |

### 🩺 Clinical Relevance
For a primary care physician or medical officer, the **VISION 2020** framework highlights the critical importance of <u>opportunistic screening</u> and early referral. Since almost half of the world's blind population suffers from unoperated cataracts, routine screening at the primary *Vision Centre* level and subsequent referral to a *Service Centre* for IOL (Intraocular Lens) implantation can directly restore a patient's functional independence. Similarly, executing school eye screening programs actively prevents long-term academic and social handicap due to simple refractive errors.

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
