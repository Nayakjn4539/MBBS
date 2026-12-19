---
status: pending
tags: []
subject: Community medicine
topic: Demography And Family Planning
up: 256
---

# What is sex ratio What is the sex

### **Sex Ratio: Concepts and Definition**

**Sex ratio** is a basic demographic characteristic defined as the **<u>number of females per 1000 males</u>** in a given population. 

There are three main types of sex ratios described in demography:
1.  **Primary sex ratio:** The ratio of females to males *at the time of conception*.
2.  **Secondary sex ratio:** The ratio *at the time of birth*.
3.  **Tertiary sex ratio:** The ratio among *mature organisms* (adults).

**<u>Interpretation of Sex Ratio:</u>**
*   **Ideal Sex Ratio:** 1000 (Equal number of males and females).
*   **Favorable Sex Ratio:** > 1000 (More females than males).
*   **Unfavorable (Adverse) Sex Ratio:** < 1000 (Fewer females than males).

---

### **Sex Ratio in India**

Historically, the sex ratio in India has been generally adverse to women and has shown a declining trend over the decades.

*   **Overall Sex Ratio:** According to the **2011 Census**, the sex ratio in India stands at **940 females per 1000 males** (with some revised estimates quoting 943).
*   **Rural vs. Urban:** The sex ratio is relatively better in rural areas (**947**) compared to urban areas (**926**).
*   **Child Sex Ratio (0–6 years):** Has seen a drastic fall to an all-time low of **914** in the 2011 Census (down from 927 in 2001).

**Table: Demographic Extremes of Sex Ratio in India (Census 2011)**

| Parameter | Highest | Lowest |
| :--- | :--- | :--- |
| **State** | Kerala (*1084*) | Haryana (*877*) |
| **Union Territory (UT)** | Pondicherry (*1038*) | Daman & Diu (*618*) |
| **District** | Mahe, Pondicherry (*1176*) | Daman, Daman & Diu (*533*) |

---

### **Reasons for Adverse/Declining Sex Ratio in India**

The "Female Deficit Syndrome" in India is largely attributed to social, environmental, and behavioral determinants rather than biological factors (as females naturally have a higher biological survival capacity).

> **Mnemonic to remember causes: "S-A-D G-I-R-L"**
> *   **S**on preference (strong cultural desire for a male child)
> *   **A**vailability of easy sex-determination tests and unsafe abortion services
> *   **D**omestic violence and lower status of women in society
> *   **G**irl child neglect (resulting in higher mortality at younger ages due to poor nutrition and healthcare)
> *   **I**lliteracy (High female illiteracy rates)
> *   **R**eproductive maternal mortality (High MMR taking a toll on adult female populations)
> *   **L**ethal practices like female feticide and female infanticide

---

### **Measures Taken by the Indian Government**

The Government of India has implemented several legal, social, and economic strategies to arrest the declining sex ratio, combat gender discrimination, and empower women:

**1. Legislative Measures:**
*   **PC-PNDT Act (1994):** The *Pre-Conception and Pre-Natal Diagnostic Techniques (Prohibition of Sex Selection) Act* prohibits the determination and disclosure of the sex of a fetus, strictly banning the misuse of ultrasound and amniocentesis for sex-selective abortions.
*   **MTP Act (1971):** *Medical Termination of Pregnancy Act* ensures safe abortions while protecting women's health, though it is strictly monitored alongside the PC-PNDT Act to prevent sex-selective termination.
*   **Prohibition of Child Marriage Act (2006):** Replaced the older Sharda Act to strictly prohibit child marriages, which are a root cause of maternal mortality and poor female health.

**2. Social Welfare & Empowerment Schemes:**
*   **Beti Bachao Beti Padhao (BBBP):** A flagship campaign to generate awareness, ensure the survival, protection, and education of the girl child, and effectively implement the PC-PNDT Act.
*   **Balika Samridhi Yojana:** Promotes the survival and care of the girl child by providing a cash incentive of Rs. 500 at the birth of a girl child (for birth order 1 or 2).
*   **Pradhan Mantri Matru Vandana Yojana (PMMVY):** Under recent modifications, financial incentives are enhanced (e.g., Rs. 6000) for the birth of a second child *only if it is a girl child*, actively promoting female births.
*   **Sukanya Samriddhi Yojana / Ujjawala Scheme:** Dedicated financial and protective schemes aimed at the comprehensive socio-economic empowerment and protection of women and girls.

**3. Health System & Policy Level Interventions:**
*   **National Population Policy (2000):** Focuses heavily on reducing Maternal Mortality Ratio (MMR) and Infant Mortality Rate (IMR), and encourages delayed marriage for girls.
*   **National Plan of Action for Children:** Set explicit targets to raise the child sex ratio (0-6 years) progressively from 914 to 950.

---

### **Public Health & Clinical Relevance**
Monitoring the sex ratio is arguably the most **<u>sensitive indicator of the status of women</u>** in any society. It serves as a vital parameter for healthcare administrators to evaluate the real-world impact of public health programs aimed at women and children. An adverse sex ratio warns the community medicine physician about impending social consequences, rising gender-based violence, and the pressing need for intensified IEC (Information, Education, and Communication) campaigns to change community mindsets.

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
