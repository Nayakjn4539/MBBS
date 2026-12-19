---
status: pending
tags: []
subject: Surgery
topic: Skin, Plastic And Reconstructive Surgery
up: 69
---

# Burn size calcualtion

### **Burn Size Calculation: Assessment of Total Body Surface Area (TBSA)**

Accurate estimation of the Total Body Surface Area (TBSA) affected by burns is the defining feature of burn referral and management. It determines the volume of fluid resuscitation required, nutritional needs, and the necessity for transfer to a specialized burn unit.

**Important Note:** When calculating TBSA, **erythema (superficial/first-degree burns) is NOT included**. Only partial thickness and full thickness burns are calculated.

---

### **1. The Palmar Surface Method (Rule of One)**

This method is useful for measuring small burns (up to 10% TBSA) or patchy/scattered burns.

*   **Technique:** The surface area of the **patient’s hand** (including the palm and fingers, from the distal wrist crease to the fingertips) is used as the unit of measure.
*   **Value:** It represents approximately **1%** of the patient's TBSA.
    *   *Note:* While technically approximately 1.25%, it is clinically utilised as 1% for ease of calculation.
*   **Utility:** Excellent for quick assessment in triage or for small, irregular burn patterns.

> [!warning] Diagram Alert
> Illustration showing the palmar surface of a hand representing 1% TBSA

---

### **2. The Wallace Rule of Nines**

This is a schematic method commonly used in prehospital and emergency settings for adults. It divides the body into areas that are multiples of 9%.

*   **Utility:** Quick and reliable for emergency assessment but has limitations.
*   **Limitations:**
    *   Tends to overestimate burn size.
    *   Inaccurate for obese patients (proportion of arms/head decreases while torso/legs increase).
    *   **Not suitable for children under 10 years of age** due to different body proportions.

#### **Adult Distribution (Wallace Rule of Nines)**

| Body Region | Percentage (TBSA) |
| :--- | :--- |
| **[[Trauma in Children#Head and Neck\|Head and Neck]]** | 9% |
| **Upper Limbs** | 9% each (18% total) |
| **Anterior Torso** | 18% (Chest 9% + Abdomen 9%) |
| **Posterior Torso** | 18% (Back and Buttocks) |
| **Lower Limbs** | 18% each (36% total) |
| **Genitalia / Perineum** | 1% |
| **TOTAL** | **100%** |

> [!warning] Diagram Alert
> Human body diagram labeled with percentages according to the Wallace Rule of Nines for an adult

**Mnemonics:**
*   **"Rule of 9s"**: Everything is a multiple of 9 (except the perineum which is the remaining 1%).

---

### **3. Lund and Browder Chart**

This is considered the **most accurate method** for determining burn size and is the standard for definitive assessment.

*   **Principle:** It recognizes that body proportions change with age.
    *   **Children:** Have a relatively larger head surface area and smaller lower limb surface area compared to adults.
*   **Application:** The chart assigns specific percentages to body parts based on age groups (e.g., 0–1 year, 1–4 years, 5–9 years, 10–14 years, 15 years, and Adult).
*   **Adjustment:** As a child ages:
    *   The percentage assigned to the **Head decreases**.
    *   The percentage assigned to the **Legs increases**.

> [!warning] Diagram Alert
> Lund and Browder chart showing body outlines for infant, child, and adult with varying percentages for head and legs based on age

---

### **Paediatric Considerations**

Children are not "small adults." Using the adult Rule of Nines on a child will lead to significant errors in fluid calculation.

*   **Modified Rule of Nines for Children:**
    *   The head accounts for a much larger portion (up to 18% in infants).
    *   The legs account for a smaller portion (approx. 14% each in infants).
*   **Fluid Resuscitation Threshold:**
    *   **Children:** Fluid resuscitation is generally required for burns **>10% TBSA**.
    *   **Adults:** Fluid resuscitation is generally required for burns **>15% TBSA**.

### **Summary of Methods**

| Method | Best Use | Key Feature |
| :--- | :--- | :--- |
| **Palmar Method** | Small burns (<10%) or scattered lesions | Patient's palm + fingers = 1% TBSA |
| **Wallace Rule of Nines** | Emergency/Pre-hospital (Adults) | Body divided into multiples of 9% |
| **Lund and Browder Chart** | Definitive Assessment (All ages) | Accounts for age-related anatomical changes (Head vs Legs) |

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
