---
status: pending
tags: []
subject: Community medicine
topic: Essential Medicines And Counterfeit Medicines
up: 626
---

# Concept of essential medicine

### **Concept of Essential Medicines**

**Essential medicines** are defined as those that satisfy the priority health care needs of the population. The core philosophy is that a limited range of carefully selected medicines leads to better health care, improved medicine management, and more cost-effective utilization of health resources. 

Exactly which medicines are regarded as "essential" remains a national responsibility, making the concept flexible and adaptable to different regional situations.

---

### **The "6 A's" of Essential Medicines**
For a drug to be classified as an essential medicine, it must consistently meet the following parameters within the context of a functioning health system:

> 🧠 **Mnemonic for the 6 A's:** 
> ***A**lways **A**void **A**ll **A**ngry **A**nd **A**ggressive* (Pharmacists!) 
> 1. **A**vailable (at all times)
> 2. **A**dequate amounts 
> 3. **A**ppropriate dosage forms 
> 4. **A**ssured quality 
> 5. **A**dequate information 
> 6. **A**ffordable (at a price the individual and community can afford)

---

### **WHO Model List of Essential Medicines**
The World Health Organization (WHO) drew up the first Model List in 1977 and updates it every two years. It serves as a guiding framework for countries to develop their own national lists. 

#### **Selection Criteria for WHO List**
Medicines are selected with due regard to:
1. **Public health relevance**
2. **Evidence on clinical efficacy and safety**
3. **Comparative cost-effectiveness**

#### **Categories of the WHO Model List**
| **List Type** | **Description** |
| :--- | :--- |
| **Core List** | Contains the minimum medicine needs for a basic health care system, listing the most safe, efficacious, and cost-effective medicines for priority conditions. |
| **Complementary List** | Contains essential medicines for priority diseases that require specialized diagnostic or care facilities, specialist medical care, or specialist training. |

---

### **National List of Essential Medicines (NLEM) - India**
India adopted the WHO concept and prepared its first NLEM in 1996, with subsequent revisions (the latest being in 2022). The list addresses India's specific disease burden and public health programs. 

**Criteria for Inclusion in the Indian NLEM:**
A drug must satisfy the following stringent conditions:
1. **Approved/Licensed:** Must be legally approved for use in India.
2. **Public Health Problem:** Must be useful in treating a disease that is a recognized public health issue in India.
3. **Evidence-Based:** Must have a proven efficacy and safety profile based on valid scientific evidence.
4. **Cost-Effective:** The *price of the total treatment* is considered, rather than just the unit price of a single pill.
5. **Guideline Alignment:** Must be aligned with current standard treatment guidelines.
6. **Stability:** Must remain stable under India's specific storage and climatic conditions.
7. **Fixed-Dose Combinations (FDCs):** Generally _not_ included unless the combination has an unequivocally proven advantage over individual ingredients in terms of efficacy, reduced side effects, or improved compliance.
8. **Healthcare Level Stratification:** Medicines are classified based on the level of health care where they are most appropriately used: **P**rimary, **S**econdary, and **T**ertiary levels.

**Clinical Relevance:** 
Adhering to the essential medicines concept prevents polypharmacy, curtails the irrational use of antibiotics (helping fight antimicrobial resistance), and ensures that a nation's health budget is spent on life-saving drugs rather than expensive, marginal "lifestyle" medications.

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
