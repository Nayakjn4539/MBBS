---
status: pending
tags: []
subject: Pharmacology
topic: Corticosteroids
up: 279
---

# Inhibitors of Steroid Biosynthesis

### **Overview of Steroid Biosynthesis Inhibitors**
Steroid biosynthesis inhibitors are pharmacological agents that block specific enzymatic steps in the production of [[adrenal steroids]], including [[glucocorticoids]], [[mineralocorticoids]], and sex hormones. These drugs are primarily indicated in conditions characterized by endogenous hormone excess, such as [[Cushing Syndrome|Cushing's syndrome]], or as adjunctive therapies to manage severe hypercortisolism.

> [!warning] Diagram Alert
> flowchart depicting the adrenal steroidogenesis pathway from cholesterol to cortisol, aldosterone, and androgens, highlighting the exact enzymatic blockade sites for aminoglutethimide, ketoconazole, metyrapone, and trilostane

### **Classification and Individual Agents**

#### **1. Metyrapone**
*   **Mechanism of Action:** Selectively inhibits the enzyme CYP11B1 (also known as 11-beta-hydroxylase). This blocks the conversion of 11-deoxycortisol to [[cortisol]], effectively reducing endogenous cortisol levels. Maximum suppression of [[steroidogenesis]] is typically achieved at doses around 4 g/day.
*   **Clinical Uses:** 
    *   Management of hypercortisolism and as adjunctive therapy following pituitary irradiation.
*   **Adverse Effects:** 
    *   Chronic use can lead to the accumulation of upstream steroid precursors. This frequently results in [[hirsutism]] and [[Systemic hypertension|hypertension]].

#### **2. Etomidate**
*   **Mechanism of Action:** Primarily known as a short-acting intravenous anesthetic, etomidate also possesses potent inhibitory effects on 11-beta-hydroxylase, thereby disrupting steroidogenesis.
*   **Clinical Uses:** 
    *   Employed off-label for the rapid control of severe hypercortisolism.
*   **Adverse Effects:** 
    *   Therapy causes decreased plasma cortisol and [[aldosterone]] levels; prolonged suppression of these hormones via extended infusion is dangerous. 
    *   Common adverse effects include injection site pain, involuntary skeletal muscle movements, nausea, and vomiting.

#### **3. [[Ketoconazole]]**
*   **Mechanism of Action:** Primarily an antifungal agent that, at appropriate systemic doses, strongly inhibits cytochrome P450 enzymes involved in adrenal steroidogenesis.
*   **Clinical Uses:** 
    *   Effectively reduces the clinical signs and symptoms of Cushing's syndrome caused by an adrenal tumor.

#### **4. Aminoglutethimide**
*   **Mechanism of Action:** Interferes with the early stages of steroid biosynthesis.
*   **Pharmacodynamic Effect:** Effectively blocks the synthesis of all three major types of adrenal steroids: glucocorticoids, mineralocorticoids, and [[androgens]].

#### **5. Trilostane**
*   **Mechanism of Action:** Functions similarly to aminoglutethimide in its downstream clinical outcome.
*   **Pharmacodynamic Effect:** Blocks the synthesis of all three classes of adrenal steroids.

#### **6. Mitotane**
*   **Mechanism of Action:** Suppresses adrenal hormone synthesis through an unknown or direct cytotoxic mechanism to the adrenal tissues.
*   **Clinical Uses:** Acts as an adrenocorticolytic agent, making it suitable for performing a medical adrenalectomy.

### **Summary Table of Steroid Inhibitors**

| Drug | Key Mechanism / Action | Clinical Application | Notable Properties & Adverse Effects |
| :--- | :--- | :--- | :--- |
| **Metyrapone** | Inhibits CYP11B1 (11-beta-hydroxylase) | Hypercortisolism, post-pituitary irradiation | Causes hypertension and hirsutism with chronic use |
| **Etomidate** | Inhibits 11-beta-hydroxylase | Rapid control of hypercortisolism | Short-acting anesthetic; dangerous prolonged aldosterone suppression |
| **Ketoconazole** | Inhibits cytochrome P450 enzymes | Cushing's syndrome via adrenal tumor | Primarily an antifungal drug |
| **Aminoglutethimide** | Blocks synthesis of all adrenal steroids | Excess adrenal steroid states | Suppresses all three steroid lineages |
| **Trilostane** | Blocks synthesis of all adrenal steroids | Excess adrenal steroid states | Suppresses all three steroid lineages |
| **Mitotane** | Suppresses adrenal hormone synthesis | Medical adrenalectomy | Mechanism is largely unknown (cytotoxic to cortex) |

### **Mnemonic**
To easily remember the major pharmacological inhibitors of adrenal steroid synthesis, remember: **"MAKE Them Mute"**
*   **M** = **Metyrapone** (Blocks 11-beta-hydroxylase)
*   **A** = **Aminoglutethimide** (Blocks *All* 3 types of adrenal steroids)
*   **K** = **Ketoconazole** (Kills CYP450 steroidogenesis enzymes)
*   **E** = **Etomidate** (Emergency rapid control of hypercortisolism)
*   **T** = **Trilostane** (Blocks all 3 types of adrenal steroids)
*   **M** = **Mitotane** (Medical adrenalectomy)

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
