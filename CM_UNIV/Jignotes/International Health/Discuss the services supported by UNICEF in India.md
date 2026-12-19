---
status: Exam
tags: []
subject: Community medicine
topic: International Health
up: 633
---

# Discuss the services supported by UNICEF in India

## **Services Supported by UNICEF in India**

The United Nations International Children's Emergency Fund (UNICEF) focuses on the **"Whole Child"** concept, shifting from disease-specific eradication to the holistic development of children. In India, UNICEF works closely with the government and agencies like WHO, FAO, and UNESCO to deliver essential services.

### **Mnemonic to Remember UNICEF Services**
*Mnemonic:* **C**hildren **C**an **F**ind **E**xtra **U**seful **G**ifts
*   **C**hild Health
*   **C**hild Nutrition
*   **F**amily and Child Welfare
*   **E**ducation
*   **U**rban Basic Services (UBS)
*   **G**OBI-FFF Campaign

---

### **1. Child Health**
*   **Vaccine & Sera Production:** Supported India's BCG vaccination programme from its very inception.
*   **Infrastructure Aid:** Assisted in establishing a Penicillin plant in Pune, a DDT plant, two plants for Triple Vaccine (DPT) manufacture, and iodized salt plants.
*   **Primary Health Care (PHC):** Focuses heavily on immunization, infant and young child care, family planning, and environmental sanitation with a special emphasis on providing safe drinking water.

### **2. Child Nutrition**
*   **Applied Nutrition Programmes:** Initiated in collaboration with FAO to stimulate rural populations to grow and consume foods required for better child nutrition.
*   **Dairy Development:** Supplied modern equipment for dairy plants in states like Maharashtra, Gujarat, Karnataka, Uttar Pradesh, West Bengal, and Andhra Pradesh.
*   **Micronutrient Deficiencies:**
    *   Provision of massive doses of **Vitamin A** in xerophthalmia-prevalent areas.
    *   Enrichment of salt with **iodine** for endemic goitre.
    *   Supply of **iron and folate** supplements to combat maternal and childhood anemias.

### **3. Family and Child Welfare**
*   Aims to improve the overall care of children both within and outside their homes.
*   Establishes and supports **day-care centres**, parent education programs, women’s clubs, and child welfare and youth agencies.

### **4. Education (Formal and Non-Formal)**
*   In collaboration with **UNESCO**, UNICEF has aided in the expansion and improvement of science teaching in India.
*   Provides science laboratory equipment, workshop tools, library books, and audio-visual aids to educational institutions to ensure schooling is relevant to the environment and future life of the children.

### **5. Urban Basic Services (UBS)**
*   Initiated in 1976 to upgrade basic services (health, nutrition, water supply, sanitation, and education).
*   **Target:** Women and children residing in urban low-income families and slums.

### **6. The GOBI-FFF Campaign**
A major strategy promoted by UNICEF for a **"Child Health Revolution"**. 
*   **G** – **G**rowth charts to better monitor child physical development.
*   **O** – **O**ral rehydration therapy to treat mild and moderate dehydration.
*   **B** – **B**reastfeeding.
*   **I** – **I**mmunization against measles, diphtheria, polio, pertussis, tetanus, and tuberculosis.
*   **F** – **F**emale education.
*   **F** – **F**amily spacing.
*   **F** – **F**ood supplements.

---

### **Clinical & Public Health Relevance**
UNICEF’s transition to the **"Whole Child"** approach bridges the gap between clinical pediatrics and preventive community medicine. For instance, the **GOBI-FFF strategy** forms the core backbone of pediatric outpatient departments and under-five clinics today. By focusing on low-cost, high-impact interventions like ORS for diarrhea, exclusive breastfeeding, and growth monitoring, UNICEF services directly act as the primary catalyst in reducing the Infant Mortality Rate (IMR) and Under-5 Mortality Rate (U5MR) in India.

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
