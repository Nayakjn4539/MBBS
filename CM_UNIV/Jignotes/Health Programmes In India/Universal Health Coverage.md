---
status: pending
tags: []
subject: Community medicine
topic: Health Programmes In India
up: 237
---

# Universal Health Coverage

### **Universal Health Coverage (UHC)**

**Definition**
According to the **High Level Expert Group (HLEG)**, Universal Health Coverage is defined as *"Ensuring equitable access for all Indian citizens in any part of the country, regardless of income level, social status, gender, caste or religion, to affordable, accountable and appropriate, assured quality health services (promotive, preventive, curative and rehabilitative) as well as services addressing wider determinants of health, with the government being the guarantor and enabler, although not necessarily the only provider"*.

> [!warning] Diagram Alert
> A pyramid flowchart illustrating the Healthcare Delivery Architecture under UHC norms, showing Level 1 (Villages) at the base up to Level 6 (Medical Colleges) at the apex

---

### **Core Framework and Global Linkage**
*   **Sustainable Development Goals (SDG):** UHC is the central pillar of **SDG 3**. Specifically, **<u>Target 3.8</u>** aims to achieve universal health coverage, including financial risk protection, access to quality essential healthcare services, and access to safe, effective, and affordable essential medicines and vaccines for all. 
*   **12th Five-Year Plan:** Establishing a system of UHC in the country was a key long-term objective of the 12th Plan, with the **National Health Mission (NHM)** acting as the primary vehicle to move towards this goal.
*   **Ayushman Bharat:** Represents a paradigm shift from a sectoral/selective approach to comprehensive UHC by adopting a *continuum of care* approach through Health and Wellness Centres and financial risk protection schemes.

### **Parallel Steps to Achieve UHC in India**
To successfully realize the goal of UHC, the implementation is designed in two parallel steps:
1.  **Essential Health Package:** Clinical services at different levels financed by the government and provided through the public health system (supplemented by contracted private providers).
2.  **Public Health Interventions:** Universal provision of high-impact, preventive, and public health interventions.

---

### **Five Levels of Health Care under UHC**
The HLEG outlined a highly structured multi-tier system for equitable health care delivery:

*   **Level 1:** Villages (Rural) and Community level in Urban areas.
*   **Level 2:** Sub Health Centers (SHCs).
*   **Level 3:** Primary Health Centers (PHCs).
*   **Level 4:** Community Health Centres (CHCs).
*   **Level 5:** District Hospitals, Medical Colleges, and other tertiary care institutions.

> **💡 Mnemonic for the 5 Levels of UHC Delivery:**
> **V**ery **S**ick **P**atients **C**an **D**ie
> *   **V** = **V**illages (Level 1)
> *   **S** = **S**ub Health Centers (Level 2)
> *   **P** = **P**HCs (Level 3)
> *   **C** = **C**HCs (Level 4)
> *   **D** = **D**istrict Hospitals (Level 5)

---

### **Key Targets Set by HLEG on UHC**
To assure quality and coverage, the HLEG defined strict manpower and infrastructural targets:

| **Parameter / Norm** | **Target** |
| :--- | :--- |
| **Beds** | 2 beds per 1000 population by 2022 |
| **ASHA** | 2 per 1000 population |
| **Doctors** | 1 per 1000 population by 2027 |
| **Nurse / Midwives** | 3 per 1 doctor by 2025 |
| **Total Health Personnel**| 23 per 10,000 population |
| **Staff at Sub Health Centre** | 2 ANMs, 1 MHW + 1 BRHC |

---

### **Other Notable HLEG Recommendations for UHC**
*   **Bachelor of Rural Health Care (BRHC):** A 3-year degree program to create a dedicated cadre of rural health care practitioners for recruitment and placement directly at Sub Health Centers.
*   **Regulatory Body:** Setting up the *National Health and Medical Facilities Accreditation Unit (NHMFAU)* to serve as an accreditation body for institutional reforms.
*   **District Health Knowledge Institute (DHKI):** To be established in districts with a population greater than 500,000 to foster continuous learning and data management.

### **Clinical Relevance & Public Health Importance**
*   **Financial Risk Protection:** Without UHC, out-of-pocket (OOP) hospital expenses easily push low- and middle-income families into catastrophic debt. UHC ensures *cashless, accessible, and paperless* care, mitigating this economic burden.
*   **Broad Determinants of Health:** UHC is not merely about hospitals. It encompasses wider determinants like safe drinking water, proper sanitation, clean environments, and adequate nutrition as essential components of health security.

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
