---
status: pending
tags: []
subject: Community medicine
topic: Demography And Family Planning
up: 271
---

# What is Net Reproduction Rate

### **Net Reproduction Rate (NRR)**

**Definition**
Net Reproduction Rate (NRR) is defined as the number of daughters a newborn girl will bear during her lifetime, assuming that she experiences the fixed age-specific fertility and mortality rates prevailing in that community. 

**Key Characteristics**
*   It is a highly sensitive demographic indicator used to measure the reproductive performance of a population.
*   It is the ***only* fertility indicator where the mortality rate is taken into account**. 
*   It is calculated using the life table method to ascertain the number of females surviving at the end of their reproductive period and the number of female children they leave behind.
*   Mathematically, NRR (or Gross Reproduction Rate) is approximately **½ of the Total Fertility Rate (TFR)**.

> [!warning] Diagram Alert
> Flowchart showing the derivation of Net Reproduction Rate: Total Fertility Rate (all children) ➔ Gross Reproduction Rate (only female children, no mortality) ➔ Net Reproduction Rate (only female children, adjusting for female mortality)

### **Interpretation of NRR**
*   **NRR = 1:** The population is exactly maintaining itself, meaning each generation of women is exactly reproducing itself. This is equivalent to attaining approximately the **2-child norm**.
*   **NRR < 1:** The reproductive performance of the population is below the replacement level, indicating that the population will eventually decrease.
*   **NRR > 1:** The population is increasing.

### **Public Health and Programmatic Relevance**
*   **Best Evaluation Tool:** NRR is considered the **best indicator** to evaluate the ultimate impact of the National Family Planning Program (NFPP).
*   **Interdependence with Contraception:** Demographers emphasize that the demographic goal of NRR = 1 can be achieved *only* if the **Couple Protection Rate (CPR) exceeds 60%** (i.e., at least 60% of eligible couples are effectively practicing family planning). 

### **Comparison: NRR vs. GRR**

| Feature | Net Reproduction Rate (NRR) | Gross Reproduction Rate (GRR) |
| :--- | :--- | :--- |
| **Basic Definition** | Number of daughters a newborn girl will bear in her lifetime, assuming current age-specific fertility **and mortality rates**. | Number of daughters a woman would bear in her lifetime, assuming current age-specific fertility rates and **no mortality**. |
| **Mortality Factor** | Mortality is **included**. | Mortality is **ignored**. |
| **Practical Utility** | Best indicator for evaluating the true impact of National Family Planning Programs. | Used to measure pure fertility output without the influence of survival chances. |

### **Mnemonic to Remember NRR vs. GRR**
To remember which rate includes mortality and which does not, use this funny phrase: 
*   **"<u>G</u>RR is <u>G</u>host-free, <u>N</u>RR <u>N</u>otes the Reaper!"**
    *   **G**RR = **G**host-free *(Assumes nobody dies; zero mortality)*
    *   **N**RR = **N**otes the Reaper *(Takes death/mortality rates into account)*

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
