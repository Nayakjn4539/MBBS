---
status: pending
tags: []
subject: Pediatrics
topic: Micronutrients In Health And Disease
up: 104
---

# Iodine

### Physiology and Functions of Iodine
Iodine is an essential trace element required for the proper functioning of the [[thyroid gland]]. 
*   It is a vital structural component of the [[thyroid hormones]], namely [[triiodothyronine]] (T3) and tetraiodothyronine or [[thyroxine]] (T4).
*   It plays a key role in regulating the [[basal metabolic rate]].
*   It is crucial for normal somatic growth and brain development, especially during the fetal period and the first three years of postnatal life.

### Dietary Sources
*   Natural sources primarily include seawater, seafood, and sea plants.
*   Soil in mountainous regions (e.g., the Himalayas, the Andes) and river valleys (e.g., Ganges valley) is notoriously deficient in iodine due to environmental leaching and erosion. 
*   Populations living in these geographical belts are at a high risk of developing [[Goiter|endemic goiter]].
*   Breast milk is an endogenous source for infants, containing up to 90 mcg/L of iodine.

### Recommended Daily Allowance (RDA)
The daily requirement of iodine varies strictly by age and physiological state.

| Age Group / Physiological State | Recommended Daily Intake |
| :--- | :--- |
| 0–5 years | 90 mcg/day |
| 6–12 years | 120 mcg/day |
| Adolescents and Adults | 150 mcg/day |
| Pregnant and Lactating Women | 200 mcg/day |

### Iodine Deficiency Disorders (IDD)
Iodine deficiency affects nearly 1.5 billion people across 130 countries. It is the most common preventable cause of mental retardation worldwide. On average, iodine deficiency is responsible for lowering population IQ scores by 13.5 points. The clinical spectrum of [[iodine deficiency disorders]] manifests differently across various stages of life.

> [!warning] Diagram Alert
> Flowchart illustrating the spectrum of iodine deficiency disorders across different age groups from fetus to adulthood

#### Spectrum of IDD by Age
| Stage of Life | Clinical Manifestations |
| :--- | :--- |
| **Fetus** | Abortions, stillbirths, congenital anomalies, increased perinatal mortality, [[Iodine#Endemic Cretinism\|endemic cretinism]] |
| **Neonate** | Neonatal goiter, endemic mental retardation, neonatal hypothyroidism |
| **Child and Adolescent** | Goiter, impaired physical and mental functions, [[Subclincial Hypothyroidism#Subclinical Hypothyroidism\|subclinical hypothyroidism]], retarded physical development |

#### Endemic Cretinism
Maternal [[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]] due to severe iodine deficiency deprives the fetus of essential thyroxine during early brain development. This leads to endemic cretinism, which has two distinct clinical phenotypes:
1.  **Neurological cretinism:** Characterized by severe [[Somatotropes|intellectual disability]], deaf-mutism, squint, and proximal spasticity and rigidity.
2.  **Myxedematous cretinism:** Features less severe intellectual impairment but presents with extreme short stature (dwarfism), coarse facial features, and [[myxedema]]. *Note: Co-existing selenium deficiency can precipitate myxedematous cretinism in iodine-deficient areas*.

> **Mnemonic for Neurological Cretinism:** 
> Remember the **4 S's**: **S**evere mental retardation, **S**quint, **S**pastic diplegia, **S**peech & hearing loss (deaf-mutism).

### Diagnosis and Screening
*   **Urinary Iodine Excretion:** Since iodine is primarily excreted in urine, 24-hour urinary iodine levels or spot urinary iodine concentration (expressed in relation to creatinine) are excellent markers for assessing community iodine sufficiency. 
    *   Levels < 100 mcg/L indicate iodine insufficiency.
    *   Levels < 20 mcg/L indicate severe iodine deficiency.
*   **Neonatal Screening:** Measurement of neonatal TSH is a reliable indicator for population IDD surveillance. If 3–19.9% of neonatal TSH values exceed 10 mIU/L, it suggests mild iodine deficiency in that community.
*   **Clinical Assessment (Goiter Grading):** The World Health Organization (WHO) grades goiter clinically to map endemicity.

#### WHO Goiter Grading System
| Grade | Clinical Findings |
| :--- | :--- |
| **Stage 0** | No goiter |
| **Stage 1A** | Goiter detectable only by palpation; not visible even with the neck fully extended |
| **Stage 1B** | Goiter palpable and visible only when the neck is fully extended (includes nodular glands) |
| **Stage 2** | Goiter visible when the neck is in a normal position; palpation is not needed for diagnosis |
| **Stage 3** | Very large goiter, easily recognizable from a considerable distance |

### Prevention and Management
*   **Universal Salt Iodization:** This is the most successful and practical public health intervention. Under the National Iodine Deficiency Disorders Control Program in India, the target iodine content is set at 30 ppm at the manufacturing level and 15 ppm at the distribution level. 
*   **Nutritional Modifications:** In areas of mild deficiency, avoiding [[Iodine#Goitrogens|goitrogens]]—substances that inhibit iodine uptake by the thyroid gland, such as Brassicas (cabbage, cauliflower) and bamboo shoots—is recommended.
*   **Prognosis of established IDD:** While goiters and overt hypothyroidism can be treated with iodine repletion and thyroxine, the neuromotor and intellectual deficits (such as deaf-mutism and mental retardation) established in endemic cretinism are permanent and irreversible.
*   **Surgical Intervention:** Surgical removal of a large goiter is rarely indicated; it is reserved exclusively for cases with physical airway obstruction or for cosmetic reasons.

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
