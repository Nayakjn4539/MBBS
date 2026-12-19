---
status: pending
tags: []
subject: Community medicine
topic: Demography And Family Planning
up: 261
---

# Demographic Cycle

The demographic cycle represents the evolutionary continuum of world population growth. It illustrates how a nation's population dynamics transition from high birth and death rates to low birth and death rates alongside socio-economic development. 

> [!warning] Diagram Alert
> Line chart depicting Crude Birth Rate (CBR) and Crude Death Rate (CDR) trends across the 5 stages of the demographic cycle, illustrating the changing demographic gap

### The 5 Stages of the Demographic Cycle

**1. First Stage (High Stationary)**
*   **Birth Rate:** High 
*   **Death Rate:** High
*   **Population Growth:** Remains **stationary** because the high birth and death rates cancel each other out.
*   **Example:** India was in this stage until 1920.

**2. Second Stage (Early Expanding)**
*   **Birth Rate:** Remains unchanged (High)
*   **Death Rate:** Begins to decline (often due to improved food supply, medical care, and mass disease control).
*   **Population Growth:** Rapid increase in population (early phase of population explosion).
*   **Example:** Many countries in South Asia and Africa are currently in this phase.

**3. Third Stage (Late Expanding)**
*   **Birth Rate:** Tends to fall (due to family planning, education, and socio-economic development).
*   **Death Rate:** Declines still further.
*   **Population Growth:** The population continues to grow because births still exceed deaths, but the *rate* of growth slows down.
*   **Example:** **India has entered this phase**. Other examples include China and Singapore.

**4. Fourth Stage (Low Stationary)**
*   **Birth Rate:** Low
*   **Death Rate:** Low
*   **Population Growth:** Becomes **stationary** again, resulting in Zero Population Growth. The country is said to have successfully undergone demographic transition.
*   **Example:** Developed western countries like the UK, Denmark, Sweden, Belgium, and Austria.

**5. Fifth Stage (Declining)**
*   **Birth Rate:** Falls *lower* than the death rate.
*   **Death Rate:** Remains low.
*   **Population Growth:** The population actually begins to shrink/decline.
*   **Example:** Germany, Hungary, Japan. 

---

### Summary Table of Demographic Cycle 

| **Stage** | **Phase Name** | **Birth Rate** | **Death Rate** | **Demographic Gap** | **Population Trend** | **Age Pyramid Shape** |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **I** | High Stationary | High | High | Narrow | Stationary | Pyramidal |
| **II** | Early Expanding | High | Declining | Increasing | Growing rapidly | Losing pyramidal shape |
| **III** | Late Expanding | Declining | Declining | Decreasing | Growing slowly | Globular |
| **IV** | Low Stationary | Low | Low | Narrow | Stationary | Cylindrical |
| **V** | Declining | Low | Declining | Reversal (Negative) | Decreasing | Losing cylindrical shape |

---

### Mnemonic for the 5 Stages
To remember the sequence of stages easily:
👉 **H**appy **E**lephants **L**ove **L**icking **D**onuts

*   **H** = **H**igh Stationary
*   **E** = **E**arly Expanding
*   **L** = **L**ate Expanding
*   **L** = **L**ow Stationary
*   **D** = **D**eclining

---

### 🩺 Public Health & Clinical Relevance

*   **The Demographic Gap:** This is the difference between the birth rate and the death rate. It is the primary driver of population explosion. The gap reaches its **maximum limit in Late Stage II** (Early Expanding).
*   **India's Public Health Goal:** Because India is currently in the Late Expanding phase (Stage III), the population is still growing. Public health policies, specifically robust **Family Planning Programs**, are targeted at rapidly reducing the Total Fertility Rate (TFR) to replacement levels (NRR=1) to push the country into Stage IV (Low Stationary).
*   **The "Demographic Bonus" (Dividend):** Occurs mostly from Stage III onwards. Falling fertility reduces the child population faster than the older population increases, leading to a temporary drop in the dependency ratio. This provides a golden window for rapid economic development if invested heavily in health and education.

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
