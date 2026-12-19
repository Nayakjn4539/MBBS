---
status: pending
tags: []
subject: Community medicine
topic: Preventive Medicine In Obstetrics, Paediatrics And Geriatrics
up: 346
---

# What are the types of growth charts

Growth charts (also known as the "Road-to-Health" charts) are visible displays of a child’s physical growth and development, originally designed by *David Morley* and later modified by the World Health Organization (WHO). While there are 49 types of growth charts used in India, the principal ones used globally and nationally are categorized below:

### 1. WHO Child Growth Standards (2006)
Developed from the Multicentre Growth Reference Study (MGRS), these charts depict normal early childhood growth under optimal environmental conditions (using healthy, exclusively breastfed infants).
*   **Parameters Included:** Weight-for-age, Length/Height-for-age, Weight-for-Length/Height, and BMI-for-age.
*   **WHO Prototype (Home-Based) Chart:** Features 2 main reference curves:
    *   **Upper Reference Curve (URC):** Corresponds to the 50th percentile for boys.
    *   **Lower Reference Curve (LRC):** Corresponds to the 3rd percentile for girls (approx. 2 standard deviations below the median). 
    *   The space between these two curves is called the **"Road to Health"**, representing the zone of normality for 95% of healthy children.

### 2. ICDS (Integrated Child Development Services) Growth Chart
India adopted the new WHO Child Growth Standards (2006) for monitoring young child growth within the ICDS and National Rural Health Mission. 
*   **Gender-Specific:** The charts are separate for boys and girls because they grow differently. They have a **blue border for boys** and a **pink border for girls**.
*   **3 Reference Curves & 3 Color Zones**:
    *   <u>**Green Band (Normal):**</u> Plotted weight falls on or above the 2nd curve (-2 SD). Indicates the child is healthy and growing well.
    *   <u>**Yellow Band (Mild to Moderate Undernutrition):**</u> Plotted weight falls between the 2nd and 3rd curves (-2 SD to -3 SD).
    *   <u>**Orange/Red Band (Severe Undernutrition):**</u> Plotted weight falls below the 3rd curve (< -3 SD). Indicates severe acute malnutrition requiring immediate referral.

### 3. Government of India (GOI) Recommended Growth Chart 
An older format that uses percentage levels of the median rather than Z-scores or standard deviations.
*   Features **4 reference curves**.
*   The curves represent **80%, 70%, 60%, and 50%** of the median (50th percentile) of the WHO reference standard.
*   <u>Grading of Malnutrition</u>:
    *   Between 80% and 70% lines: 1st degree (Mild) malnutrition.
    *   Between 70% and 60% lines: 2nd degree (Moderate) malnutrition.
    *   Between 60% and 50% lines: 3rd degree (Severe) malnutrition.
    *   Below 50% line: 4th degree (Grade IV) malnutrition.

### 4. Historical and Regional Reference Standards
*   **Harvard (Boston) Standards:** Based on longitudinal observations of North European children from 1930 to 1956. Widely used historically but replaced because they do not reflect international breastfed infant growth patterns.
*   **NCHS 1977 Growth Curves:** Based on US cross-sectional data; previously recommended by WHO before the 2006 MGRS standards were developed.
*   **CDC 2000 Charts:** A modification of the NCHS charts based on US surveys between 1963 and 1994.
*   **Euro-Growth 2000 Charts:** Based on longitudinal data of European subjects followed from birth to 5 years.

---

### Comparative Summary Table

| Feature | WHO Prototype Chart | ICDS Growth Chart | GOI Recommended Chart |
| :--- | :--- | :--- | :--- |
| **Standard Base** | WHO MGRS 2006 | WHO MGRS 2006 | Older WHO Reference |
| **Gender Specificity**| Unisex | Separate (Pink/Blue) | Unisex |
| **Reference Curves** | 2 curves | 3 curves | 4 curves |
| **Zoning** | "Road to Health" space | Green, Yellow, Orange/Red | 80%, 70%, 60%, 50% lines |

---

### Mnemonic to Remember Types of Growth Charts
**<u>W</u>**e **<u>I</u>**ntroduce **<u>N</u>**ew **<u>C</u>**harts **<u>H</u>**ere!
*   **W** = **W**HO 2006 Standards
*   **I** = **I**CDS Growth Charts (India)
*   **N** = **N**CHS 1977 Standards
*   **C** = **C**DC 2000 Charts
*   **H** = **H**arvard (Boston) Standards

---

### Clinical Relevance
*   **The Direction of Growth is Paramount:** The direction of the child's growth curve is far more important than the exact position of a single plotted dot. 
*   **Early Warning Sign:** A flattening or falling (downward) weight curve signals *growth failure*. This is the earliest sign of Protein-Energy Malnutrition (PEM) and can precede clinical signs of malnutrition by weeks or even months, indicating a need for urgent nutritional intervention and special care.

> [!warning] Diagram Alert
> Illustration of the ICDS Growth Chart showing the X-axis (Age in months), Y-axis (Weight in kg), and the three color-coded bands: Green (Normal), Yellow (Mild/Moderate Malnutrition), and Red/Orange (Severe Malnutrition)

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
