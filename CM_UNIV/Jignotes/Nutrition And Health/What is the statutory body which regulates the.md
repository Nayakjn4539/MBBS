---
status: pending
tags: []
subject: Community medicine
topic: Nutrition And Health
up: 376
---

# What is the statutory body which regulates the

### **Statutory Body Regulating Food Quality and Safety in India**

The **Food Safety and Standards Authority of India (FSSAI)** is the primary statutory body responsible for regulating food quality and safety in India. 

*   **Established under:** Food Safety and Standards Act (FSSA), 2006.
*   **Ministry:** Ministry of Health and Family Welfare, Government of India.
*   **Core Objectives & Functions:**
    *   To lay down *science-based standards* for articles of food.
    *   To regulate their manufacture, storage, distribution, sale, and import.
    *   To ensure the availability of safe and wholesome food for human consumption.
    *   To act as a single statutory body, repealing previous fragmented acts such as the *Prevention of Food Adulteration (PFA) Act, 1954* and the *Milk and Milk Products Order, 1992*.

> [!warning] Diagram Alert
> Flowchart illustrating the organizational hierarchy of FSSAI under the Ministry of Health and Family Welfare, showing its major regulatory functions (Manufacture -> Storage -> Distribution -> Sale -> Import)

---

### **Food Fortification**

**Definition:** 
Food fortification is defined as the process whereby nutrients are added to foods (in relatively small quantities) to maintain or improve the quality of the diet of a group, a community, or a population.

**Criteria for Suitable Fortification:**
For a food vehicle and nutrient to qualify for fortification, they must meet specific criteria:
*   The vehicle must be consumed consistently by the relevant population.
*   The added nutrient must not contribute to a hazardous excess (toxicity).
*   There must be no noticeable change in the *color, odor, taste, or consistency* of the food.
*   The cost must remain affordable and not rise beyond the reach of the poor.

> **Mnemonic to remember Fortification Criteria: S-A-F-E**
> *   **S**taple food (must be consumed regularly by the target population)
> *   **A**ffordable (price should not increase)
> *   **F**lavor, color, and odor must remain unchanged
> *   **E**xact amount (must provide benefit without causing toxicity)

#### **Common Permitted Food Fortifications in India**

| **Food Vehicle** | **Fortified Nutrient(s)** | **Public Health Purpose** |
| :--- | :--- | :--- |
| **Common Salt** | Iodine | To prevent endemic goiter and other Iodine Deficiency Disorders (IDDs). |
| **Salt (Twin/Double Fortified)** | Iron + Iodine | To combat both nutritional anemia and iodine deficiency. |
| **Vanaspati Ghee / Margarine** | Vitamin A & Vitamin D | Regulated to contain **2500 IU** of Vitamin A and **175 IU** of Vitamin D per 100 grams to prevent Xerophthalmia and Rickets. |
| **Drinking Water** | Fluoride | Fluoridation of water is done to prevent dental caries. |

---

### **Food Additives**

**Definition:**
Food additives are *non-nutritious substances* added intentionally to food, generally in small quantities, to improve its appearance, flavor, texture, or storage properties. 

#### **Classification of Food Additives**

**1. First Category (Intentional & Generally Safe):**
These are intentionally added and are generally considered safe for human consumption within permissible limits.
*   **Colouring agents:** e.g., Saffron, Turmeric.
*   **Flavouring agents:** e.g., Vanilla essence.
*   **Sweeteners:** e.g., Saccharin, Cyclamate.
*   **Preservatives:** e.g., Sodium benzoate, Sorbic acid, Acetic acid.

**2. Second Category (Incidental & Unsafe):**
These are contaminants that incidentally find their way into food through packing, processing steps, environmental conditions, or farming practices (like insecticides). These are generally unsafe and pose health hazards.

#### **Public Health & Clinical Relevance of Food Additives**
*   **Toxicity and Carcinogenesis:** Uncontrolled or indiscriminate use of food additives poses severe health hazards. For example, the excessive use of *nitrites and nitrates* (often used as meat preservatives) can lead to the production of **nitrosamines** in the body, which are highly toxic and potent **carcinogens** implicated in gastrointestinal cancers.
*   **Adulteration Threshold:** If a food contains additives that are *not permitted*, or if a permitted additive exceeds the *permissible legal limit*, the food is legally classified as **adulterated food**.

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
