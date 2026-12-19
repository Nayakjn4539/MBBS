---
status: pending
tags: []
subject: Community medicine
topic: Demography And Family Planning
up: 258
---

# Fertility indicators

Fertility indicators are statistical measures used to assess the actual reproductive performance of a population. Stillbirths, fetal deaths, and abortions are strictly excluded when measuring fertility. 

### **1. Basic Fertility Rates**

**1. Crude Birth Rate (CBR)**
*   **Definition:** Number of live births per 1000 estimated mid-year population in a given year.
*   **Formula:** `(Number of live births / Mid-year population) × 1000`.
*   **Limitation:** It is an <u>unsatisfactory measure</u> because the denominator includes the entire population (males, children, old age groups) who are not exposed to childbearing. 

**2. General Fertility Rate (GFR)**
*   **Definition:** Number of live births per 1000 women in the reproductive age group (15–44 or 49 years) in a given year.
*   **Formula:** `(Number of live births / Mid-year female population aged 15-49) × 1000`.
*   **Significance:** A *better measure* than CBR because the denominator is restricted to women capable of childbearing. 
*   **Limitation:** Not all women in the denominator are actually exposed to the risk of childbirth (e.g., unmarried or widowed women).

**3. General Marital Fertility Rate (GMFR)**
*   **Definition:** Number of live births per 1000 *married* women in the reproductive age group (15–44 or 49) in a given year. 

**4. Age-Specific Fertility Rate (ASFR)**
*   **Definition:** Number of live births in a year to 1000 women in any *specified age group* (e.g., 20-24 years).
*   **Significance:** A much more precise measure that throws light on the fertility pattern of different age cohorts. It is a <u>sensitive indicator</u> of family planning achievements.

---

### **2. Synthetic / Advanced Fertility Indicators**

> [!warning] Diagram Alert
> Flowchart showing the refinement of fertility indicators: Entire Population (CBR) -> Reproductive Age Females (GFR) -> Specific Age Groups (ASFR) -> Completed Family Size (TFR) -> Female Offspring Only (GRR) -> Accounting for Female Mortality (NRR)

| Indicator | Core Definition | Public Health Significance |
| :--- | :--- | :--- |
| **Total Fertility Rate (TFR)** | Average number of children a woman would bear in her reproductive life span if she experienced the current ASFRs. | Represents the approximate magnitude of **completed family size**. It is the *best indicator* for evaluating national family planning programs. |
| **Gross Reproduction Rate (GRR)** | Average number of **girls** that would be born to a woman throughout her reproductive span, assuming **no mortality**. | Ignores life expectancy. Tells us if the population of women is replacing itself, *assuming* all daughters survive. |
| **Net Reproduction Rate (NRR)** | Number of daughters a newborn girl will bear during her lifetime assuming fixed age-specific fertility **and mortality rates**. | *The most important demographic indicator.* An NRR = 1 indicates that each generation of women is exactly replacing itself. |

---

### **3. Supplementary Fertility Indicators**

*   **Child-Woman Ratio:** Number of children 0–4 years of age per 1000 women of child-bearing age (15–49 years). *Useful where birth registration statistics do not exist or are inadequate*.
*   **Pregnancy Rate:** Ratio of the number of pregnancies (including live births, stillbirths, and abortions) in a year to married women aged 15–44 or 49 years. 
*   **Abortion Rate:** The annual number of all types of abortions per 1000 women of child-bearing age.
*   **Abortion Ratio:** Calculated by dividing the number of abortions performed by the number of live births over the same period.

---

### **Mnemonic to Remember the Hierarchy of Fertility Indicators**

**"<u>C</u>razy <u>G</u>uys <u>A</u>lways <u>T</u>hink <u>G</u>irls <u>N</u>ag"**
*   **C** = **C**rude Birth Rate (Whole population)
*   **G** = **G**eneral Fertility Rate (All women 15-49)
*   **A** = **A**ge-Specific Fertility Rate (Women in specific age bands)
*   **T** = **T**otal Fertility Rate (Total children per woman)
*   **G** = **G**ross Reproduction Rate (Total daughters per woman, no mortality)
*   **N** = **N**et Reproduction Rate (Total daughters per woman, *with* mortality)

---

### **Clinical and Public Health Relevance**

*   **Targeting Population Stabilization:** The ultimate long-term demographic goal of a country is to achieve a stable population. This is reached when the **Replacement Level of Fertility** is attained, which corresponds to a **TFR of 2.1** and an **NRR of 1**.
*   **Couple Protection Rate (CPR) Correlation:** Demographers have established that in order to achieve the coveted demographic goal of NRR = 1, the **Effective Couple Protection Rate (CPR) must exceed 60%** in the community. 
*   **Monitoring Programs:** ASFR and TFR are practically utilized to evaluate the impact of community-level interventions like the distribution of oral contraceptives or the promotion of tubectomy/vasectomy campaigns.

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
