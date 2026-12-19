---
status: pending
tags: []
subject: Community medicine
topic: Medicine And Social Sciences
up: 423
---

### **The Small Family Norm**

The **small family norm** is a cornerstone concept of the National Family Welfare Programme in India. It advocates for couples to restrict their family size to improve the overall quality of life, ensure adequate resources for each family member, and achieve national demographic stabilization. 

A small difference in family size makes a massive difference in the country's birth rate. A reduction of even one child per family over a decade has a tremendous impact on national population growth.

#### **Evolution of the Small Family Norm in India**
The concept has evolved considerably over the decades as the population crisis became more severe:

| Decade | Promoted Family Size | Famous Slogan / Campaign Focus |
| :--- | :--- | :--- |
| **Initially** | 3-child family model | General limitation of births |
| **1970s** | 3-child norm | _"Do Ya Teen Bas"_ (Two or three are enough) |
| **1980s** | 2-child norm | Transitioning to stricter family limitation |
| **Currently** | 2-child norm | _"Sons or Daughters - two will do"_ |

#### **Current Themes of the Campaign**
The modern campaign for the small family norm heavily relies on three integrated pillars:
1. **"Sons or Daughters - two will do"** (Eradicating male child preference).
2. **"Second child after 3 years"** (Promoting adequate birth spacing).
3. **"Universal Immunization"** (Ensuring child survival so parents do not over-reproduce out of fear of infant mortality).

#### **Symbol of the Programme**
The concept of the small family norm and the Family Welfare Programme is universally symbolized in India by the **<ins>Inverted Red Triangle</ins>**.

> [!warning] Diagram Alert
> A simple, bold drawing of an inverted equilateral red triangle, which is the universal symbol for family planning in India

---

### **Demographic Goals & National Population Policy (NPP 2000)**
The overarching demographic goal of promoting the small family norm is to achieve a **Net Reproduction Rate (NRR) of 1**. This is equivalent to attaining the 2-child norm and is aimed at stabilizing India's population at approximately 1,533 million by the year 2050 AD.

The **National Population Policy (NPP) 2000** vigorously promotes the small family norm to achieve replacement levels of Total Fertility Rate (TFR = 2.1). To encourage this, the government introduced several rewards and incentives:

*   **For Communities:** Panchayats and Zila Parishads are rewarded and honoured for exemplary performance in universalizing the small family norm, reducing infant mortality, and promoting literacy.
*   **For Below Poverty Line (BPL) Couples:** A special reward is given to BPL couples who:
    1. Marry after the legal age of marriage.
    2. Register their marriage.
    3. Have their first child *only after* the mother reaches 21 years of age.
    4. **Accept the small family norm**.
    5. Adopt a terminal method of family planning (sterilization) after the birth of their second child.

---

### **Mnemonic to Remember the Core Campaign**

To remember the three main themes of the current Small Family Norm campaign, just remember **"2 S.U."** (Too Sue!):
*   **2** - **2** children: *"Sons or Daughters - two will do"*
*   **S** - **S**pacing: *"Second child after 3 years"*
*   **U** - **U**niversal Immunization

---

### **Clinical and Social Relevance**
*   **Maternal Health:** Restricting the number of births and maintaining a 3-year spacing interval prevents maternal nutritional depletion, severe anemia, and obstetric complications (like uterine rupture or postpartum hemorrhage) which are heavily associated with grand multiparity.
*   **Child Health:** A smaller family ensures that a child receives their full share of love, care, and nutrition. It effectively acts as primary prevention against Protein-Energy Malnutrition (PEM) and reduces the frequency of infectious diseases like gastroenteritis and respiratory infections, which are common in overcrowded, large families. 
*   **Socio-economic Lift:** The economic status of the family improves directly, allowing for better access to education, healthy food, and healthcare services, thereby breaking the vicious cycle of poverty and disease.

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
