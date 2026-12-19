---
status: pending
tags: []
subject: Community medicine
topic: International Health
up: 640
---

# What are the activities of UNICEF

### **<u>Activities of UNICEF (United Nations Children's Fund)</u>**

UNICEF (established in 1946, HQ in New York) has shifted its focus from emergency relief to the holistic concept of the ***"Whole Child"***, ensuring long-term personal, physical, and mental development. 

To easily remember the four broad domains of UNICEF's activities, use this funny mnemonic: 
**Mnemonic:** **W-H-E-N** (*"UNICEF always asks WHEN will the children be safe?"*)
*   **W**elfare (Family and Child)
*   **H**ealth (Child Health)
*   **E**ducation
*   **N**utrition (Child Nutrition)

#### **1. <u>Child Health</u>**
*   **Vaccine Production & Supply:** Substantial aid for the production of vaccines and sera, providing massive support to the Universal Immunization Program (e.g., BCG vaccination).
*   **Primary Health Care (PHC):** Focuses heavily on infant and young child care, family planning, and safe motherhood.
*   **Environmental Sanitation:** Promoting safe, sufficient drinking water and adequate sanitation to reduce childhood illnesses.

#### **2. <u>Child Nutrition</u>**
*   **Nutritional Interventions:** Development and distribution of low-cost protein-rich food mixtures.
*   **Specific Prophylaxis Programs:** 
    *   *Mega-doses of Vitamin A* in areas endemic for xerophthalmia.
    *   *Iodine enrichment of salt* for endemic goiter.
    *   *Iron and folate supplements* to combat anemias.
*   **Applied Nutrition Programs:** Run in collaboration with the FAO to help rural populations grow and consume foods required for better child nutrition.

#### **3. <u>Family and Child Welfare</u>**
*   **Care Improvement:** Enhancing the care of children within and outside their homes.
*   **Social Support Systems:** Setting up parent education programs, day-care centers, youth agencies, and women’s clubs.

#### **4. <u>Education (Formal & Non-formal)</u>**
*   **Collaboration with UNESCO:** UNICEF assists in the expansion and improvement of science teaching.
*   **Resource Provision:** Providing science laboratory equipment, workshop tools, audiovisual aids, and library books.

---

### **<u>The GOBI-FFF Campaign</u>**
This is UNICEF's flagship child survival strategy aiming for a *"Child Health Revolution"*. 

**Mnemonic to remember GOBI-FFF:** 
**G**iant **O**wls **B**ite **I**nsects, **F**rogs, **F**ish & **F**lowers!

| Acronym Letter | Strategy | Key Focus & Actions |
| :--- | :--- | :--- |
| **G** | **G**rowth Monitoring | Using *Growth Charts* (Road to Health charts) to actively monitor child development and detect early malnutrition. |
| **O** | **O**ral Rehydration Therapy | Treating and preventing mild to moderate dehydration caused by diarrheal diseases using ORS. |
| **B** | **B**reastfeeding | Promoting exclusive breastfeeding for 6 months to provide immunity and optimal nutrition. |
| **I** | **I**mmunization | Protection against 6 major vaccine-preventable diseases (TB, Polio, Diphtheria, Pertussis, Tetanus, Measles). |
| **F** | **F**emale Education | Educating mothers, directly correlating with improved child survival and health metrics. |
| **F** | **F**amily Spacing | Promoting proper birth spacing to protect maternal health and ensure better care for each child. |
| **F** | **F**ood Supplements | Providing targeted nutritional supplementation to vulnerable pregnant women and children. |

---

### **<u>Other Key Initiatives</u>**
*   **Urban Basic Services (UBS):** Initiated in 1976, this project aims to upgrade basic services (health, nutrition, water supply, and sanitation) specifically targeting women and children in urban slums.
*   **IMNCI Strategy:** UNICEF, along with the WHO, developed the *Integrated Management of Neonatal and Childhood Illness* strategy, combining improved case management with aspects of nutrition and immunization. 
*   **Baby-Friendly Hospital Initiative (BFHI):** Created jointly with WHO to encourage and certify maternity hospitals that follow optimal infant feeding practices and support breastfeeding.

**Clinical & Public Health Relevance:** 
UNICEF's **GOBI-FFF** strategy and its heavy investments in cold-chain/immunization infrastructure form the backbone of global child survival. The meticulous application of *Oral Rehydration Therapy (ORT)* and *Immunization* has drastically reduced both the **Infant Mortality Rate (IMR)** and **Under-5 Mortality Rate (U5MR)** in developing nations by breaking the deadly malnutrition-infection cycle.

> [!warning] Diagram Alert
> A flowchart illustrating the "Whole Child" Concept showing the integration of the four main domains (Health, Nutrition, Education, Welfare) converging into the GOBI-FFF strategy for ultimate Child Survival and Development.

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
