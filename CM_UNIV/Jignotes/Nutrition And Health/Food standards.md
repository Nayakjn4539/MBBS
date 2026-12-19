---
status: pending
tags: []
subject: Community medicine
topic: Nutrition And Health
up: 382
---

# Food standards

# **Food Standards in India**

Food standards are essential public health measures designed to ensure the availability of safe, wholesome, and unadulterated food for human consumption. They establish science-based limits for quality, additives, and contaminants, regulating the manufacture, storage, distribution, sale, and import of food products.

### **1. Codex Alimentarius**
*   **Governing Body:** Joint FAO/WHO Food Standards Programme.
*   **Scope:** International market.
*   **Significance:** The *Codex Alimentarius Commission* is the principal organ protecting consumer health globally. The food standards in India are fundamentally based on the guidelines set by the Codex Alimentarius.

### **2. Prevention of Food Adulteration (PFA) Standards**
*   **Governing Body:** Central Committee for Food Standards (under the PFA Act, 1954).
*   **Nature:** **Mandatory**.
*   **Significance:** These standards establish a *minimum level of quality* of foodstuffs attainable under Indian conditions. Any food that does not conform to these minimum standards is legally considered adulterated. 

### **3. AGMARK Standards**
*   **Governing Body:** Directorate of Marketing and Inspection, Government of India.
*   **Nature:** *Voluntary*.
*   **Significance:** It gives the consumer an assurance of quality in accordance with strictly laid-down standards. AGMARK standards express degrees of excellence that are *above* the mandatory PFA standards.

### **4. Bureau of Indian Standards (BIS)**
*   **Governing Body:** Bureau of Indian Standards (formerly Indian Standards Institution/ISI).
*   **Nature:** *Voluntary*.
*   **Significance:** The **ISI mark** on any article of food is a guarantee of good quality. Like AGMARK, it expresses a degree of excellence above the basic PFA standards.

### **5. Food Safety and Standards Authority of India (FSSAI)**
*   **Governing Body:** Ministry of Health & Family Welfare, Government of India.
*   **Nature:** **Mandatory** statutory body.
*   **Significance:** Established under the **Food Safety and Standards Act, 2006**, FSSAI was created to consolidate older overlapping laws into a *single reference point*. 
*   **Key Action:** It repealed and replaced multiple older acts and orders, including the PFA Act 1954, Milk and Milk Products Order 1992, and Meat Food Products Order 1973. It lays down science-based standards to regulate the entire food chain from manufacture to import.

---

### **Summary Table of Food Standards**

| Standard Name | Operating Level | Nature of Standard | Key Feature / Objective |
| :--- | :--- | :--- | :--- |
| **Codex Alimentarius** | International | Reference Standard | Joint FAO/WHO standard; forms the basis of Indian standards. |
| **PFA Standards** | National | **Mandatory** | Ensures the *minimum acceptable quality* of food. |
| **AGMARK** | National | *Voluntary* | Assurance of quality; superior to baseline PFA standards. |
| **BIS (ISI Mark)** | National | *Voluntary* | Guarantee of quality for processed/manufactured items. |
| **FSSAI** | National | **Mandatory** | Single statutory umbrella body consolidating all Indian food laws. |

---

### **Mnemonics to Remember Food Standards**
**"<u>C</u>razy <u>P</u>eople <u>A</u>lways <u>B</u>uy <u>F</u>ood"**
*   **C** = **C**odex Alimentarius
*   **P** = **P**FA Standards
*   **A** = **A**GMARK
*   **B** = **B**ureau of Indian Standards (BIS/ISI)
*   **F** = **F**SSAI

---

### **Clinical & Public Health Relevance**
Strict enforcement of food standards directly prevents foodborne intoxications and infections. Poor food standardization can lead to severe community outbreaks:
*   **Epidemic Dropsy:** Caused by mustard oil adulterated with *Argemone mexicana* seeds (Sanguinarine toxin), leading to bilateral pedal edema, glaucoma, and cardiac failure.
*   **Neurolathyrism:** Caused by mixing *Khesari dal (Lathyrus sativus)* in regular pulses. Its toxin (BOAA) causes spastic paraplegia of the lower limbs.
*   **Aflatoxicosis:** Improper storage of groundnuts and maize leads to *Aspergillus flavus* growth, releasing Aflatoxins ($B_1$ and $G_1$), which are potent hepatotoxins and carcinogens.
*   **Food Fortification:** Food standards dictate mandatory fortification limits, such as requiring iodized salt to have **30 ppm iodine at the production level** and **15 ppm at the consumer level** to eliminate Iodine Deficiency Disorders (IDD).

> [!warning] Diagram Alert
> A pyramid or flowchart showing the hierarchy of food standards in India, with FSSAI at the apex as the regulatory umbrella, Codex Alimentarius as the international base reference, PFA as the minimum mandatory floor, and AGMARK/BIS stacked above PFA representing voluntary excellence.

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
