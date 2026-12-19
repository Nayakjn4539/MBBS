---
status: pending
tags: []
subject: Community medicine
topic: Medicine And Social Sciences
up: 426
---

# Enumerate any two Socio Economic Status Scale for

### Socio-Economic Status (SES) Scales for Rural Areas

In community medicine, assessing the socio-economic status of rural families requires tailored scales that account for specific rural lifestyles, social dynamics, and agricultural assets. 

The two most prominent Socio-Economic Status (SES) scales used for rural areas are:

#### 1. **Udai Pareek Scale**
This scale is specifically formulated for rural populations. Its most unique feature is that it **does not depend on monetary income**. Instead, it evaluates rural assets and social standing.
*   **Parameters Assessed (9 Variables):**
    1.  Caste
    2.  Occupation of the head of the family
    3.  Education of the head of the family
    4.  Level of social participation
    5.  Landholding
    6.  Housing
    7.  Farm power (e.g., draught animals, tractors)
    8.  Material possessions
    9.  Family (type and size).
*   **Scoring System:** Each component is given a weighted score, which is summed up to place the family into one of five SES categories (Class I to Class V).

#### 2. **Modified B.G. Prasad Scale**
This is a highly versatile and widely used scale applicable to **both rural and urban families**.
*   **Parameter Assessed:** It is based exclusively on a single variable: **Per capita monthly income**.
*   **Characteristics:** Because it relies entirely on income, this scale must be periodically updated and modified to adjust for inflation, using the All-India Consumer Price Index (CPI).

---

### 📊 Summary Table of Rural SES Scales

| Name of the Scale | Target Area | Key Determining Factor(s) |
| :--- | :--- | :--- |
| **Udai Pareek Scale** | Rural areas only | 9 socio-economic and asset-based parameters (*Income is excluded*) |
| **Modified B.G. Prasad Scale** | Both Rural and Urban areas | Per capita monthly income |
| **Radhukar Scale** | Rural areas only | Social and economic variables |
| **Shirpurkar Scale** | Rural areas only | Social and economic variables |

*(Note: Radhukar and Shirpurkar scales are also valid rural SES scales, though much less commonly tested than Udai Pareek and B.G. Prasad)*.

---

### 🧠 Mnemonic

To easily remember the 9 parameters of the **Udai Pareek Scale**, use this funny and useful mnemonic: 
**"<u>C</u>ows <u>O</u>ften <u>E</u>at <u>L</u>eaves, <u>S</u>o <u>F</u>armers <u>H</u>ave <u>M</u>ore <u>F</u>un!"**

*   **C** - **C**aste
*   **O** - **O**ccupation
*   **E** - **E**ducation
*   **L** - **L**andholding
*   **S** - **S**ocial participation
*   **F** - **F**arm power
*   **H** - **H**ousing
*   **M** - **M**aterial possessions
*   **F** - **F**amily size/type

---

### 🏥 Public Health & Clinical Relevance
*   **Epidemiology of Diseases:** Assessing SES is crucial because health and disease are not equally distributed across social classes. Communicable diseases, undernutrition, and high infant mortality rates are heavily concentrated in the lower rural socio-economic classes due to poor environmental sanitation, lack of education, and limited purchasing power.
*   **Targeted Health Programs:** Correctly identifying the SES of a rural family allows healthcare workers to ensure that vulnerable, low-SES families receive the benefits of national welfare and poverty alleviation programs (e.g., *Janani Suraksha Yojana* cash assistance, *Rashtriya Swasthya Bima Yojana*).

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
