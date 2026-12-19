---
status: pending
tags: []
subject: Community Medicine
topic: COMMUNICABLE DISEASES
up: 118
---
# Yellow fever vaccine

### **Yellow Fever Vaccine (17D Vaccine)**

**[[Yellow Fever]]** is a zoonotic viral hemorrhagic disease. Vaccination is the most effective control strategy for prevention and is crucial for international travel regulations.

### **1. Vaccine Characteristics**
*   **Type:** [[Combined Vaccines\|Live attenuated vaccine]].
*   **Strain:** **17D Strain** (Non-virulent strain grown in chick embryo).
*   **Form:** Freeze-dried (Lyophilized) product.
*   **Sensitivity:** It is highly **heat sensitive** and light sensitive.

### **2. Administration and Dosage**

| Parameter | Specification |
| :--- | :--- |
| **Dose** | 0.5 ml, |
| **Route** | Subcutaneous, |
| **Site** | Insertion of Deltoid muscle, |
| **Age** | > 9 months of age (irrespective of age in adults), |
| **Diluent** | **Cold Physiological Saline**, |

**Clinical Relevance (Handling):**
*   The vaccine must be stored between +5°C and -30°C (preferably below zero) until use.
*   **Reconstitution Rule:** Once reconstituted with cold saline, it must be kept on ice, away from sunlight, and used within **half an hour** (30 minutes). If not used, it must be discarded.

### **3. Immunity and Validity**
*   **Onset of Immunity:** Begins on the **7th day** after vaccination.
*   **Duration of Immunity:** Effectively **Life-long**.
*   **International Certificate of Vaccination:**
    *   **Validity Start:** Valid from **10 days** after the date of vaccination.
    *   **Validity Duration:** **Life-long** (Formerly valid for 10 years; amended by IHR in 2016).

> [!warning] Diagram Alert
> Map showing Yellow Fever Endemic Zones in Africa and South America for travel advisory context

### **4. Contraindications**
The vaccine is generally safe, but contraindicated in specific groups:
1.  **Infants:** < 9 months (Risk of vaccine-associated encephalitis).
2.  **Pregnancy:** Generally contraindicated. Only given during outbreaks if the risk of infection outweighs the risk to the fetus.
3.  **Allergy:** Persons with severe allergy to **Egg protein** (Prepared in chick embryo).
4.  **Immunodeficiency:** Symptomatic [[HIV  AIDS|HIV/AIDS]], thymus disorders, or immunosuppressive therapy.

### **5. Adverse Events (AEFI)**
*   **Common:** Mild headache, myalgia, low-grade fever (2–5% of vaccinees) occurring 5–10 days after vaccination.
*   **Rare/Serious:**
    *   Anaphylaxis (mainly in egg-allergic individuals).
    *   Vaccine-associated neurotropic disease.
    *   Vaccine-associated viscerotropic disease.

### **6. Drug Interaction**
*   **Cholera Vaccine:** Yellow fever and Cholera vaccines should **not** be given together. They interfere with each other's antibody response.
*   **Rule:** A gap of at least **3 weeks** should be maintained between the two.

### **7. India and Yellow Fever (Public Health Importance)**
India is classified as a **Yellow Fever Receptive Area**.
*   **Conditions present for transmission:**
    *   Abundance of vector ([[Medical Entomology Mosquitoes|Aedes aegypti]]).
    *   Susceptible human and monkey (Macacus) population.
    *   Favorable climatic conditions.
*   **Missing Factor:** The **Virus** is absent in India.
*   **Quarantine Measures:**
    *   Travelers arriving from endemic zones without a valid certificate are placed in **Quarantine**.
    *   **Duration:** **6 Days** (The maximum incubation period of Yellow Fever).
    *   **Disinfection:** Aircraft and ships from endemic areas undergo aerosol spraying to destroy vectors.

---
### **Mnemonic: YELLOW**
*   **Y** - **Y**ields immunity in 7 days (Valid after 10).
*   **E** - **E**gg allergy is a contraindication.
*   **L** - **L**ive attenuated (17D Strain).
*   **L** - **L**ife-long validity of certificate.
*   **O** - **O**nly **0**.5 ml Subcutaneous.
*   **W** - **W**ait 3 weeks before giving Cholera vaccine.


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
