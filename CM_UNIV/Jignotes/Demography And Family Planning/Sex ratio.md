---
status: pending
tags: []
subject: Community medicine
topic: Demography And Family Planning
up: 275
---

### **Sex Ratio**

**Definition**
The sex ratio is defined as the **number of females per 1000 males** in a given geographical area during a specific period. It is one of the most basic and vital demographic characteristics of a population.

**Formula**
> **Sex Ratio** = $\frac{\text{Total Number of Females}}{\text{Total Number of Males}} \times 1000$

---

### **Types of Sex Ratio**
Demographically, the sex ratio is assessed at three different stages of life:
1. **<u>Primary Sex Ratio</u>**: Ratio at the time of *conception*.
2. **<u>Secondary Sex Ratio</u>**: Ratio at the time of *birth*.
3. **<u>Tertiary Sex Ratio</u>**: Ratio of *mature organisms* (adults).

---

### **Interpretation of Sex Ratio**
*   **Ideal Sex Ratio:** 1000 (Equal number of males and females, representing a 50:50 evolutionary stable ratio).
*   **Favorable Sex Ratio:** > 1000 (Females > Males). Commonly seen in developed countries due to higher female life expectancy.
*   **Unfavorable (Adverse) Sex Ratio:** < 1000 (Females < Males). Commonly seen in developing nations, including India.

---

### **Child Sex Ratio (CSR)**
*   **Definition:** The number of female children aged **0–6 years** per 1000 male children aged 0–6 years.
*   **Significance:** It is a much more specific and sensitive indicator of recent demographic trends, gender discrimination, and female feticide than the overall sex ratio.

---

### **Sex Ratio Statistics: India (Census 2011)**
India has historically suffered from an adverse sex ratio, often referred to as the *"Female Deficit Syndrome"*. 

| **Parameter** | **Statistic / Region** | **Value** |
| :--- | :--- | :--- |
| **Overall Sex Ratio (India)** | National Average | **940 - 943** |
| | Rural India | 947 |
| | Urban India | 926 |
| **State-wise (Overall)** | **Highest:** Kerala | **1084** |
| | **Lowest:** Haryana | **877** |
| **Union Territory-wise** | **Highest:** Pondicherry | 1038 |
| | **Lowest:** Daman & Diu | 618 |
| **District-wise** | **Highest:** Mahe (Pondicherry) | 1176 |
| | **Lowest:** Daman | 533 |
| **Child Sex Ratio (0-6 years)**| National Average | **914 - 919** |
| | Highest CSR: Mizoram | 971 |
| | Lowest CSR: Haryana | 830 |

---

### **Reasons for Unfavorable (Declining) Sex Ratio in India**

To easily recall the socio-demographic factors driving the adverse sex ratio, remember why girls are **"M.I.S.S.I.N.G"**:

*   **M** – **Male child preference**: Deep-rooted cultural and traditional bias preferring sons.
*   **I** – **In-utero sex determination**: Misuse of prenatal diagnostic techniques leading to female feticide.
*   **S** – **Smaller family norm**: Couples stopping reproduction once a male child is born, but continuing if they have girls.
*   **S** – **Status of women**: Lower social status and gender-based discrimination.
*   **I** – **Illiteracy**: High female illiteracy leading to lack of empowerment.
*   **N** – **Neglect of the girl child**: Leading to higher female mortality at younger ages due to poor nutrition and delayed healthcare seeking.
*   **G** – **Gender violence**: High maternal mortality and domestic violence contributing to female deaths.

---

### **Public Health & Clinical Relevance**

*   **Status Indicator:** The sex ratio is the most sensitive indicator of the status of women, gender equity, and social justice in a community.
*   **Demographic Evaluation:** Evaluating the sex ratio across a population pyramid helps identify working population distributions and dependency burdens. An asymmetrical population pyramid (bulging on the male side) highlights an unfavorable sex ratio.
*   **Policy Implementation:** The sharply declining Child Sex Ratio (CSR) triggered strict enforcement of the **PC-PNDT Act** (Pre-Conception and Pre-Natal Diagnostic Techniques Act) to ban sex-selective abortions. It also led to the launch of national campaigns like *"Beti Bachao Beti Padhao"* (Save the Girl Child, Educate the Girl Child) to reverse this trend.

> [!warning] Diagram Alert
> A double histogram (population pyramid) comparing male and female population distributions by age groups, visually highlighting the asymmetry in the Indian demographic structure, alongside a line graph demonstrating the declining trend of the child sex ratio over the last few decades.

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
