---
status: pending
tags: []
subject: Community medicine
topic: Health Information And Basic Medical Statistics
up: 586
---

### **Demographic Profile of India**

The demographic profile of India is characterized by rapid population growth, a large population base, and a transition towards lower fertility and mortality rates. India is currently in the **Third Stage (Late Expanding Phase)** of the demographic cycle, where the death rate declines further, and the birth rate tends to fall, but the population continues to grow because births still exceed deaths.

#### **Core Characteristics of India's Demography**
*   **Massive Population Base:** India is the second most populous country globally, holding about 17.5% of the world's population on just 2.4% of the global land area.
*   **High Fertility & Family Size:** Though declining, the fertility rates historically contributed to a large population momentum.
*   **Declining Mortality:** There has been a steady and significant decline in the Crude Death Rate (CDR) due to better healthcare and control of epidemics.
*   **"Young" Population:** Approximately 26.2% of the Indian population is below 15 years of age. 
*   **High Dependency Ratio:** Sits at **48.73%** (2020), meaning every economically productive member supports almost one dependent.
*   **Rural Predominance:** About 65% of the population resides in rural areas, primarily dependent on agriculture.

---

#### **Key Demographic Indicators (Latest Estimates)**

| Demographic Indicator | Current Value |
| :--- | :--- |
| **Total Population** (2022) | 1,412 million |
| **Crude Birth Rate (CBR)** (2022) | 18.7 per 1000 mid-year population |
| **Crude Death Rate (CDR)** (2022) | 7.2 per 1000 mid-year population |
| **Annual Growth Rate** (2022) | 1.3% |
| **Population Doubling Time** | 30 years (at current growth rate) |
| **Total Fertility Rate (TFR)** (2020) | 2.0 children per woman |
| **Population Density** (2020) | 464 persons per sq. km |
| **Sex Ratio** (2018-2020) | 907 females per 1000 males |
| **Child Sex Ratio** (0-6 years) | 914 girls per 1000 boys (2011 Census) |
| **Adult Literacy Rate** (2011) | 74.04% (Males: 82.14%, Females: 65.46%) |
| **Life Expectancy at Birth** (2020) | 67 years (Males), 70 years (Females) |

---

#### **Structural Composition**

**1. Age and Sex Pyramid**
*   India's age-sex pyramid is typical of a developing country: it features a **broad base** and a **tapering top**.
*   The broad base indicates a high birth rate and a large proportion of children/youth.
*   *Trend:* The proportion of children (<15 years) is gradually declining, while the proportion of the elderly (>65 years) is slowly rising, pointing towards future demographic aging.
*   > [!warning] Diagram Alert
> A side-by-side bar chart showing a broad-based, triangular Population Pyramid representing the age and sex distribution of India, typical of a developing nation

**2. Sex Ratio Trends**
*   Historically, India has suffered from a **"Female Deficit Syndrome"**, meaning the sex ratio has generally been adverse to women.
*   A low sex ratio indicates strong male-child preference, female feticide, neglect of the girl child, and higher maternal mortality.

**3. Dependency Ratio**
*   Subdivided into **Young Age Dependency Ratio** (38.3%) and **Old Age Dependency Ratio** (9.8%).
*   Because fertility is declining, India is currently experiencing a **"Demographic Bonus" (or Demographic Dividend)**—a temporary phase where the working-age population grows faster than the dependent population. 

---

### **Mnemonics**

To remember the core features of India's Demographic Profile, use the funny mnemonic **"BRIDES Y"** (Imagine a young Indian bride analyzing census data!):

*   **B** - **B**road-based population pyramid
*   **R** - **R**ural majority (65%)
*   **I** - **I**mproving literacy, but still gaps
*   **D** - **D**eclining death rate
*   **E** - **E**xpanding (Stage 3 of demographic cycle)
*   **S** - **S**ex ratio is unfavorable to females
*   **Y** - **Y**oung population base

---

### **Public Health & Clinical Relevance**

*   **The "Double Burden" of Disease:** The shifting demographic profile (increasing life expectancy and aging) coupled with epidemiological transition means India faces a dual challenge: grappling with unresolved communicable diseases (TB, Malaria) while combating a massive surge in non-communicable diseases (NCDs like Diabetes, Hypertension, and Cancer).
*   **Maternal and Child Health (MCH) Load:** A high birth rate and young population mean that maternal and pediatric cases constitute a massive proportion of the clinical load at primary and secondary healthcare levels.
*   **Geriatric Planning:** As the top of the population pyramid slowly widens, there is an urgent need to build infrastructure for geriatric healthcare (e.g., National Programme for Health Care of the Elderly - NPHCE) to handle chronic morbidities.
*   **Family Planning Imperative:** Identifying *Target* and *Eligible Couples* to promote the small family norm (Net Reproduction Rate = 1) is absolutely critical to stabilizing the population by checking the high birth momentum.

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
