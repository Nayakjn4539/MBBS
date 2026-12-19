---
status: pending
tags: []
subject: Community Medicine
topic: HEALTH INFORMATION & BASIC MEDICAL STATISTICS
up: 409
---

# Rate, ratio and proportion

### **Tools of Measurement in Epidemiology**

In epidemiology and medical statistics, disease magnitude and frequency are expressed using three basic tools: **Rate**, **Ratio**, and **Proportion**. A clear understanding of these terms is essential for the interpretation of epidemiological data.

---

### **1. Ratio**

*   **Definition:** A ratio expresses a relation in size between two random quantities. It is the result of dividing one quantity by another.
*   **Key Characteristic:** The **numerator is NOT a component of the denominator**. The two quantities may be completely unrelated.
*   **Formula:** $x : y$ or $\frac{x}{y}$
*   **Examples:**
    1.  **[[Fertility Indicators|Sex Ratio]]:** $\frac{\text{Number of females}}{\text{Number of males}} \times 1000$.
    2.  **Doctor-population ratio:** One doctor per 1000 population.
    3.  **[[Indicators of Health|Maternal Mortality Ratio]] (MMR):** $\frac{\text{Number of maternal deaths}}{\text{Number of live births}}$. (Note: This is a ratio because the denominator—live births—is different from the population at risk—pregnant women).

---

### **2. Proportion**

*   **Definition:** A proportion indicates the relation in magnitude of a part of the whole. It is a specific type of ratio.
*   **Key Characteristic:** The **numerator is ALWAYS included in the denominator**.
*   **Expression:** It is usually expressed as a **percentage (%)**. The multiplier is 100.
*   **Formula:** $\frac{a}{a+b} \times 100$
*   **Examples:**
    1.  **Prevalence:** $\frac{\text{Total cases (old+new)}}{\text{Total population}} \times 100$. Prevalence is *always* a proportion, never a rate.
    2.  **Case Fatality Rate (CFR):** $\frac{\text{Deaths due to disease}}{\text{Cases of that disease}} \times 100$. Despite the name "Rate", CFR is mathematically a **Proportion**.

---

### **3. Rate**

*   **Definition:** A rate measures the occurrence of some particular event (e.g., disease development or death) in a defined population during a given time period. It measures the *speed* or velocity at which events occur.
*   **Key Characteristic:**
    *   The **numerator is a part of the denominator**.
    *   It includes a specific **time dimension** (usually a year).
    *   It uses a **multiplier** (1000, 10,000, or 100,000) to avoid fractions.
*   **Elements of a Rate:**
    1.  Numerator
    2.  Denominator
    3.  Time specification
    4.  Multiplier
*   **Examples:**
    1.  **Crude Death Rate:** $\frac{\text{Deaths in a year}}{\text{Mid-year population}} \times 1000$.
    2.  **Incidence Rate:** Measures new cases over a period of time.

---

### **Comparison Table: Rate vs. Ratio vs. Proportion**

| Feature | **Ratio** | **Proportion** | **Rate** |
| :--- | :--- | :--- | :--- |
| **Numerator vs. Denominator** | Numerator is **NOT** part of the denominator. | Numerator **IS** part of the denominator. | Numerator **IS** part of the denominator. |
| **Relationship** | Quantities may be unrelated ($x/y$). | Relation of a part to the whole. | Occurrence of an event over **time**. |
| **Multiplier** | None (usually expressed as $x:y$). | Usually **100** (Percentage). | 1000, 10,000, or 100,000. |
| **Time Element** | Not necessarily involved. | Not necessarily involved. | **Essential** (speed of occurrence). |
| **Examples** | Sex Ratio, Maternal Mortality Ratio. | Prevalence, Case Fatality Rate. | Crude Death Rate, Incidence. |

> [!warning] Diagram Alert
> create a flowchart showing the hierarchy of these terms: Tools of Measurement -> (Branch 1: Rate), (Branch 2: Ratio), (Branch 3: Proportion), with a small box under each defining the Numerator/Denominator relationship

---

### **Important Exam Notes & Mnemonics**

*   **Mnemonic for Ratio:** **"R**elatives**"** $\rightarrow$ Like distant relatives, the Numerator and Denominator are **unrelated** (Numerator is not in Denominator).
*   **Mnemonic for Proportion:** **"P**art of the whole**"** $\rightarrow$ Numerator is part of Denominator. Usually a **P**ercentage.
*   **Mnemonic for Rate:** **"R**unning**"** $\rightarrow$ Involves speed and **Time**.

### **Clinical Relevance**
*   **Prevalence (Proportion):** Used by administrators to plan hospital beds and manpower needs.
*   **Incidence (Rate):** Used to study the etiology of a disease and evaluate preventive measures.
*   **Common Pitfalls:**
    *   **Maternal Mortality Ratio (MMR)** is a *Ratio* because the denominator (live births) is not the exact population at risk (pregnant women).
    *   **Case Fatality Rate (CFR)** is actually a *Proportion* representing the killing power of a disease.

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
