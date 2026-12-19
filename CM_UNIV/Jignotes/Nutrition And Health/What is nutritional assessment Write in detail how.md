---
status: pending
tags: []
subject: Community medicine
topic: Nutrition And Health
up: 377
---

# What is nutritional assessment Write in detail how

### **Nutritional Assessment: Definition and Objectives**

**Nutritional assessment** is a comprehensive evaluation conducted to obtain precise information on the prevalence and geographic distribution of nutritional problems within a given community. 

**Primary Objectives:**
*   To identify individuals or population groups **"at risk"** or in the greatest need of assistance.
*   To map out the exact magnitude of malnutrition (both undernutrition and overnutrition).
*   To develop, implement, and evaluate the effectiveness of health care programs tailored to the community's specific nutritional needs.

***

### **Methods of Nutritional Assessment in a Community**

Proper evaluation demands a multi-angled approach covering all stages in the natural history of nutritional diseases. 

**Mnemonic to remember the methods:** 
> 💡 **CABFAVE** (Think: **C**razy **A**nts **B**ite **F**at **A**pples **V**ery **E**agerly)
> *   **C** - **C**linical examination
> *   **A** - **A**nthropometry
> *   **B** - **B**iochemical evaluation
> *   **F** - **F**unctional assessment
> *   **A** - **A**ssessment of dietary intake
> *   **V** - **V**ital and health statistics
> *   **E** - **E**cological studies

> [!warning] Diagram Alert
> Flowchart showing the multi-angled approach to community nutritional assessment branching into the 7 CABFAVE components

---

#### **1. Clinical Examination**
It is the simplest, most practical, and most essential feature of all nutritional surveys. It involves looking for specific physical signs associated with malnutrition.

*   **Key Signs to look for:**
    *   *Hair/Face:* Moon face, sparse/pluckable hair, flag sign (Kwashiorkor).
    *   *Eyes:* Bitot’s spots, conjunctival xerosis (Vitamin A deficiency).
    *   *Mouth/Neck:* Angular stomatitis (Vitamin B deficiency), thyroid enlargement/goitre (Iodine deficiency).
*   *Limitations:* Clinical signs are often subjective, non-specific (can be caused by non-nutritional factors), and cannot accurately *quantify* the hidden magnitude of malnutrition.

#### **2. Anthropometry**
A widely used, inexpensive, and non-invasive measure of the physical dimensions and gross composition of the human body. It is highly sensitive over the full spectrum of malnutrition.

*   **Core Measurements:** 
    *   Weight, Height/Length, Mid-Upper Arm Circumference (MUAC), Skinfold thickness, Head and Chest circumference.
*   **Key Indicators in Children:**
    1.  **Weight-for-Age (WFA):** Measures *Underweight* (indicates both acute and chronic malnutrition).
    2.  **Height-for-Age (HFA):** Measures *Stunting* (indicates past/chronic malnutrition or prolonged growth faltering).
    3.  **Weight-for-Height (WFH):** Measures *Wasting* (indicates recent/acute malnutrition).
*   **Adult Assessment:** Body Mass Index (BMI) and Waist-to-Hip Ratio (WHR) are used to assess chronic energy deficiency or obesity.

> 🏥 **Clinical Relevance:** **Shakir's Tape** is an invaluable field instrument used to measure MUAC in children aged 6 months to 5 years. A reading of **< 12.5 cm (Red Zone)** indicates severe acute malnutrition requiring immediate institutional referral.

#### **3. Biochemical and Laboratory Assessment**
Detects marginal nutrient deficiencies before clinical signs appear by measuring nutrient concentration in body fluids. While precise, these tests are time-consuming and expensive, so they are often conducted on a representative sub-sample of the community.

**Table: Common Biochemical Tests in Nutrition Surveys**

| **Nutrient** | **Biochemical Test / Indicator** | **Normal Value** |
| :--- | :--- | :--- |
| **Overall Nutrition** | Haemoglobin estimation, Stool/Urine routine | Varies by age/sex |
| **Vitamin A** | Serum retinol | > 20 mcg/dl |
| **Iodine** | Urinary iodine excretion | > 100 mcg/L |
| **Protein** | Serum albumin | > 3.5 g/dl |
| **Vitamin C** | Leucocyte ascorbic acid | 15 mcg/10⁸ cells |
| **Folate** | Serum folate / Red cell folate | 6.0 mcg/ml / 160 mcg/ml |

#### **4. Functional Assessment**
An emerging class of diagnostic tools that evaluate the physiological consequences of nutrient deficiencies. 
*   *Examples:* Dark adaptation test (Vitamin A), Prothrombin time (Vitamin K), Erythrocyte fragility (Vitamin E, Selenium), and Leucocyte phagocytic capacity (Protein/Energy, Iron).

#### **5. Assessment of Dietary Intake (Diet Survey)**
Diet surveys measure actual food consumption at the household or individual level to identify dietary inadequacies compared to Recommended Dietary Allowances (RDA).

*   **Common Methods:**
    *   <u>Weighment of Raw Foods:</u> The most widely used and accurate method in India. Food to be cooked is weighed daily for 7 days (known as **"One Dietary Cycle"**).
    *   <u>24-Hour Recall (Oral Questionnaire):</u> Quick retrospective inquiry of food eaten in the last 24-48 hours. Quick but relies heavily on memory.
    *   <u>Weighment of Cooked Foods:</u> Accurate but difficult to gain community acceptance.
    *   <u>Domestic Food Balance Method:</u> Stocktaking of food inventory at the start and end of the week.

#### **6. Vital and Health Statistics**
Analyzing community mortality and morbidity data helps identify high-risk groups.
*   **Key Indicators:**
    *   **1 to 4 years Mortality Rate:** The *most specific* and reliable indicator of protein-energy malnutrition in a community.
    *   **Infant Mortality Rate (IMR)** & **Low Birth Weight (LBW) Rate:** Heavily influenced by maternal malnutrition. 
    *   **Morbidity Data:** High rates of measles, recurrent diarrhea, and parasitic infestations strongly correlate with community undernutrition.

#### **7. Assessment of Ecological Factors**
Malnutrition is a man-made disease and the end result of interacting ecological factors. Assessing these gives a complete "ecological diagnosis" to target root causes.
*   *Food Balance Sheets:* Indirect assessment of national/regional per capita food availability.
*   *Socio-economic Factors:* Family size, occupation, income, and cultural food taboos (e.g., discarding colostrum).
*   *Conditioning Influences:* Endemicity of bacterial, viral, and parasitic infections (e.g., hookworm causing iron loss).
*   *Health Services:* Availability and utilization of Primary Health Care, immunization, and sanitation services.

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
