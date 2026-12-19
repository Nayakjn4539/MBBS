---
status: pending
tags: []
subject: Community medicine
topic: Principles Of Epidemiology And Epidemiological Methods
up: 80
---

# Isolation and Quarantine

### **Isolation**

**Definition:** 
<u>Isolation</u> is defined as the separation of infected persons or animals from others, for the **period of communicability**, in such places and under such conditions as to prevent or limit the direct or indirect transmission of the infectious agent to those who are susceptible.

**Key Features:**
*   **Target Group:** It applies to persons who are known to be **ill** with a contagious disease (i.e., **Cases**).
*   **Level of Prevention:** Represents **Secondary Level of Prevention** (Early diagnosis and treatment).
*   **Duration:** Throughout the **period of communicability** (until clinical recovery and the patient is free of infection). 

**Types of Isolation:**
1.  **Strict isolation:** To prevent transmission of highly contagious or virulent infections spread by both air and contact (e.g., requires private room, masks, gowns, and gloves).
2.  **Contact isolation:** For less highly transmissible infections spread primarily by close or direct contact.
3.  **Respiratory isolation:** To prevent transmission over short distances through the air (requires masks for close contact).
4.  **Tuberculosis (AFB) isolation:** For pulmonary TB with positive sputum smears. Requires a private room with special ventilation.
5.  **Enteric precautions:** For infections transmitted by direct or indirect contact with feces.
6.  **Drainage/secretion precautions:** To prevent infections transmitted by contact with purulent material or drainage from an infected body site.
7.  **Blood/body fluid precautions (Universal Precautions):** To prevent infections transmitted by contact with infected blood or body fluids (e.g., HIV, HBV).

---

### **Quarantine**

**Definition:** 
<u>Quarantine</u> is the limitation of freedom of movement of apparently **well (healthy) persons or domestic animals** who have been exposed to a communicable disease. This restriction is done to prevent effective contact with the unexposed, in case the infection should occur. 

*Historical Note:* The word comes from the Italian *quaranta giorni* (meaning "40 days"). It was originally applied in the 14th century to detain ships from plague-stricken countries for 40 days.

**Key Features:**
*   **Target Group:** It applies to healthy individuals who have been exposed to the disease but may or may not become ill (i.e., **Susceptible Contacts**).
*   **Level of Prevention:** Represents **Primary Level of Prevention** (Specific protection).
*   **Duration:** Restricted for a period of time **not longer than the longest usual incubation period** of the disease.
*   **Current Status:** In modern public health, strict quarantine has largely been replaced by **active surveillance**.

**Types of Quarantine:**
1.  **Absolute or complete quarantine:** Total limitation of freedom of movement for the duration of the longest incubation period.
2.  **Modified quarantine:** A selective, partial limitation of freedom of movement (e.g., exclusion of exposed children from school).
3.  **Segregation:** Separation of a specific part of a group for special control or observation (e.g., moving susceptible children to the homes of immune persons).

---

### **Differences Between Isolation and Quarantine**

| Parameter | Isolation | Quarantine |
| :--- | :--- | :--- |
| **Application** | Done for **Cases** themselves | Done for **Healthy contacts** of cases |
| **Status of Individual** | Known to be **ill/infected** | Apparently **healthy** but exposed |
| **Duration** | Maintained till **clinical recovery** (Period of communicability) | Maintained till the **maximum incubation period** |
| **Level of Prevention** | **Secondary prevention** (Treatment) | **Primary prevention** (Specific Protection) |
| **Primary Goal** | Stop the infected person from spreading the agent | Observe for signs of illness and prevent potential spread |

---

### **Mnemonics**

**"I for I, Q for Q"**
*   **I**solation is for the **I**ll.
*   **Q**uarantine is for the **Q**uestionable (exposed contacts). 

**"C.I.C.Q."** (Read as: *See I, See Q*)
*   **C**ases are **I**solated.
*   **C**ontacts are **Q**uarantined.

---

### **Clinical Relevance**

*   **Yellow Fever:** International health regulations require unvaccinated travelers coming from yellow fever endemic zones to be quarantined. The quarantine period for Yellow fever is **6 days**, which matches its maximum incubation period.
*   **COVID-19 Pandemic:** This provided a classic real-world application of both principles. Patients testing positive for SARS-CoV-2 were *isolated* (typically for 10-14 days), while healthy family members or close contacts were *quarantined* to observe if symptoms would develop over the virus's incubation period.
*   **Eradication Success:** The application of strict isolation, coupled with ring immunization, was one of the critical epidemiological strategies that led to the global eradication of Smallpox. 

> [!warning] Diagram Alert
> A side-by-side flowchart showing a diseased individual (Case) going into Isolation (Secondary prevention) for the period of communicability, versus a healthy exposed individual (Contact) going into Quarantine (Primary prevention) for the maximum incubation period.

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
