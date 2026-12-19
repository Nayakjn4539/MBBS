---
status: pending
tags: []
subject: Community Medicine
topic: INTERNATIONAL HEALTH
up: 468
---

# Functions of UNICEF

### Functions of [[UNICEF]] (United Nations International Children's Emergency Fund)

UNICEF is a specialized agency of the United Nations, established in 1946 initially to help children in war-ravaged countries. Currently, its focus has shifted from specific disease eradication campaigns to the concept of the **"Whole Child"**, addressing the needs of children as an integral part of a country's development.

The main functions and areas of service can be categorized as follows:

#### 1. Child Health
UNICEF provides substantial aid for the production of vaccines and sera to fight major communicable diseases.
*   **Vaccine Production:** It has supported India's BCG vaccination programme and helped establish a Penicillin plant (Pune), a DDT plant (Delhi), and units for the manufacture of Triple Vaccine (DPT) and Tetanus Toxoid.
*   **Primary Health Care (PHC):** Focuses on immunization, infant care, family planning, and control of infectious diseases.
*   **Sanitation:** Assists in environmental sanitation programs, emphasizing safe drinking water.

#### 2. Child Nutrition
Malnutrition is a priority area. UNICEF moved from simply distributing milk to long-term nutritional strategies.
*   **Supplementary Feeding:** Development of low-cost protein-rich food mixtures.
*   **Applied Nutrition Programme:** Collaborates with [[UNICEF and Other Agencies\|FAO]] to help rural populations grow and eat nutritious foods (kitchen gardens, poultry, fisheries).
*   **Micronutrient Supplementation:**
    *   **Vitamin A:** Prophylaxis against [[Xerophthalmia]] (nutritional blindness).
    *   **Iodine:** Enrichment of salt (Universal Iodization) to control [[Goiter|Goitre]].
    *   **Iron/Folate:** To combat anemia in mothers and children.

#### 3. Family and Child Welfare
The aim is to improve the care of children within and outside their homes.
*   **Parental Education:** Teaching parents about child-rearing and health.
*   **Day Care:** Establishing day-care centers and creches for children of working mothers.
*   **Training:** Training of child welfare workers.

#### 4. Education (Formal and Non-Formal)
*   **Science Education:** UNICEF assists in the expansion and improvement of science teaching (e.g., providing laboratory equipment, library books, and audio-visual aids).
*   **Relevance:** Emphasizes schooling that is relevant to the child's environment and future life.

---

### The GOBI-FFF Campaign
UNICEF promotes a low-cost, high-impact strategy known as the "Child Health Revolution" centered around the GOBI-FFF campaign to reduce child mortality.

| Acronym | Strategy | Purpose |
| :--- | :--- | :--- |
| **G** | **G**rowth Monitoring | Use of [[Assesment of Physical Growth\|Growth Charts]] to detect malnutrition early. |
| **O** | **O**ral Rehydration | Use of [[Acute Diarrhoeal Diseases\|ORS]] to treat dehydration from diarrhea. |
| **B** | **B**reast Feeding | Promotion of exclusive breastfeeding. |
| **I** | **I**mmunization | Protection against the "Killer Six" (TB, Polio, Diphtheria, Pertussis, Tetanus, Measles). |
| **F** | **F**emale Education | Educating mothers improves child survival rates. |
| **F** | **F**amily Spacing | Spacing births (at least 2-3 years) improves maternal and child health. |
| **F** | **F**ood Supplements | Providing extra food to pregnant women and malnourished children. |

---

### Clinical & Public Health Relevance
*   **Cold Chain:** UNICEF plays a critical role in supplying [[Cold Chain Equipment and Maintenance|Cold Chain]] equipment (ILRs, Deep Freezers) essential for the [[Universal Immunization Program and NIS\|Universal Immunization Programme]] (UIP) in India.
*   **Urban Basic Services (UBS):** Focuses on upgrading basic services (water, sanitation, health) for women and children in urban slums.
*   **Emergency Relief:** Provides rapid humanitarian aid during natural disasters (floods, earthquakes) or conflicts.

---

### Mnemonic
To remember the core functions of UNICEF, think of **"NEW C"**:

*   **N** - **N**utrition (Iodine, Vit A, Applied Nutrition)
*   **E** - **E**ducation (Science kits, GOBI)
*   **W** - **W**elfare (Family and Child welfare)
*   **C** - **C**hild Health (Vaccines, PHC)

*(And always remember **GOBI-FFF** for the specific strategies!)*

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
