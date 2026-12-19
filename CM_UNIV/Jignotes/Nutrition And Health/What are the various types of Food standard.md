---
status: pending
tags: []
subject: Community medicine
topic: Nutrition And Health
up: 387
---

# What are the various types of Food standard

### Types of Food Standards

Food standards are critical guidelines formulated to ensure the safety, quality, and wholesomeness of food for human consumption. In India and internationally, these standards prevent deceptive trade practices, food adulteration, and protect consumers from health hazards. 

Here are the various types of food standards you must know:

**1. Codex Alimentarius**
*   **Origin:** Formulated by the joint **FAO/WHO Food Standards Programme**. 
*   **Scope:** It is the principal international standard for the global food market.
*   **Significance:** Protects the health of consumers internationally. The food standards in India are fundamentally based on the guidelines of the Codex Alimentarius.

**2. PFA Standards (Prevention of Food Adulteration Act, 1954)**
*   **Origin:** Established by the **Central Committee for Food Standards** under the PFA Act (1954).
*   **Scope:** Sets the _mandatory_ minimum level of quality for foodstuffs attainable under Indian conditions.
*   **Significance:** Any food not conforming to these minimum standards is legally considered adulterated. *(Note: PFA and related acts have now been consolidated under FSSAI)*.

**3. AGMARK Standards**
*   **Origin:** Set by the **Directorate of Marketing and Inspection**, Government of India.
*   **Scope:** Purely _voluntary_ standards.
*   **Significance:** Gives the consumer an assurance of quality and expresses degrees of excellence above the mandatory PFA minimum standards. It is heavily utilized for raw agricultural commodities.

**4. Bureau of Indian Standards (BIS / ISI Mark)**
*   **Origin:** Regulated by the **Bureau of Indian Standards**.
*   **Scope:** Purely _voluntary_ standards.
*   **Significance:** The **ISI mark** on any article of food is a strict guarantee of good quality. Like Agmark, it expresses a degree of excellence above the baseline PFA standards. 

**5. Food Safety and Standards Authority of India (FSSAI)**
*   **Origin:** Established under the **Food Safety and Standards Act (FSSA), 2006**.
*   **Scope:** Mandatory overarching regulatory framework in India.
*   **Significance:** Introduced as a **single statutory body** and reference point relating to food safety and standards. It repealed and consolidated all older multi-level food laws, including the PFA Act 1954 and the Milk and Milk Products Order 1992, clearing up confusion among consumers and manufacturers.

---

### Summary Table: Food Standards at a Glance

| **Food Standard** | **Governing Body / Origin** | **Nature of Standard** | **Core Objective** |
| :--- | :--- | :--- | :--- |
| **Codex Alimentarius** | FAO / WHO | International | Global baseline for food safety & trade. |
| **FSSAI** | Ministry of Health & Family Welfare | **Mandatory** | Single unified statute for food safety in India. |
| **PFA** | Central Committee for Food Standards | **Mandatory** *(Historically)* | Set minimum quality; now merged into FSSAI. |
| **AGMARK** | Directorate of Marketing & Inspection | _Voluntary_ | Assurance of agricultural product quality. |
| **BIS (ISI Mark)** | Bureau of Indian Standards | _Voluntary_ | Guarantee of overall product excellence. |

---

### 🧠 Mnemonic to Remember Food Standards
**"<u>F</u>at <u>C</u>ats <u>P</u>lay <u>A</u>round <u>B</u>read"**
*   **F** - **F**SSAI
*   **C** - **C**odex Alimentarius
*   **P** - **P**FA Standards
*   **A** - **A**GMARK
*   **B** - **B**IS (Bureau of Indian Standards)

---

### 🩺 Public Health & Clinical Relevance
Enforcing strict food standards is the primary level of prevention against **Food Toxicants and Adulteration Diseases**. Lack of adherence to these standards leads to severe public health outbreaks:
*   **Epidemic Dropsy:** Caused by mixing _Argemone mexicana_ oil (Sanguinarine toxin) with mustard oil. Causes bilateral edema, glaucoma, and cardiac failure.
*   **Neurolathyrism:** Caused by mixing _Khesari dal_ (Lathyrus sativus containing BOAA toxin) into regular pulses, leading to spastic paralysis of the lower limbs.
*   **Aflatoxicosis:** Improper storage of groundnuts/maize leads to _Aspergillus flavus_ fungal toxins, causing liver cirrhosis and hepatoma.

> [!warning] Diagram Alert
> A flowchart showing the hierarchy of Food Standards in India, placing FSSAI at the top umbrella, branching down into mandatory (old PFA) and voluntary (AGMARK, BIS) standards, with Codex Alimentarius depicted as the global reference standard.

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
