---
status: pending
tags: []
subject: Pharmacology
topic: Thyroid Hormones And Thyroid Inhibitors
up: 238
---

# Forms of Thyroid Hormones

#### 1. Levothyroxine (Synthetic T4)
- **Nature**: It is the synthetic sodium salt of the naturally occurring isomer of [[thyroxine]] (T4).
- **Mechanism of Action**: It functions identically to endogenous T4. Once in the circulation, it acts as a prohormone and is converted into the more biologically active hormone [[triiodothyronine]] (T3) in peripheral tissues by the action of deiodinase enzymes.
- **Pharmacokinetics**:
  - **Routes of Administration**: Available as oral tablets, liquid-filled capsules, and a lyophilized powder for intravenous injection.
  - **Absorption**: Oral absorption is incomplete (approximately 80%) and takes place in the stomach and small intestine. Absorption is optimally enhanced when the drug is taken on an empty stomach, usually 20 minutes before food.
  - **Distribution**: It is highly bound to plasma proteins, predominantly [[thyroxine-binding globulin]] (TBG).
  - **Half-Life**: It possesses a long plasma half-life of approximately 7 days, which allows for convenient once-daily dosing. Due to this long half-life, if a daily dose is missed, a double dose can be taken the next day without significantly altering [[thyroid-stimulating hormone]] (TSH) levels.
- **Therapeutic Uses**:
  - **Drug of Choice (DOC)**: It is the standard, first-line medication for replacement therapy in all forms of[[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]]].
  - **Thyroid Cancer**: Utilized in high doses to suppress endogenous TSH secretion, which helps prevent the growth and recurrence of TSH-dependent [[Thyroid Carcinomas|thyroid carcinoma]].
  - **Myxoedema Coma**: The intravenous formulation is used as a critical emergency treatment for this severe, life-threatening form of hypothyroidism.
- **Adverse Effects & Cautions**:
  - Dosage requirements generally need to be increased during pregnancy.
  - Therapy must be titrated carefully in the elderly and in patients with underlying heart conditions, as supratherapeutic doses (thyrotoxicosis symptoms) can precipitate or worsen [[ischemic heart disease]], [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]] (such as [[atrial fibrillation]]), and [[osteoporosis]].

#### 2. Liothyronine (Synthetic T3)
- **Nature**: It is the synthetic sodium salt of the naturally occurring isomer of triiodothyronine (T3).
- **Pharmacokinetics**:
  - Unlike levothyroxine, it has a much shorter half-life (around 1 day) and a more rapid onset of action. 
- **Therapeutic Uses**:
  - **Myxoedema Coma**: Can be administered via the intravenous route for the rapid correction of severe hypothyroidism.
  - **Preparation for [[Radioactive Iodine]] Therapy**: Used temporarily via the oral route in patients with thyroid cancer who are being withdrawn from levothyroxine to stimulate endogenous TSH production prior to radioactive iodine ablation. Its short half-life minimizes the duration of symptomatic hypothyroidism before the procedure can be performed.

#### 3. Combination Preparations (T4/T3)
- Although combination products containing both T4 and T3 exist, levothyroxine monotherapy remains the standard of care because normal peripheral conversion mechanisms naturally supply the required T3 to the tissues.

**Mnemonic to remember the key features of Levothyroxine:**
**L-E-V-O**
- **L**ong half-life (~7 days)
- **E**mpty stomach (for optimal absorption)
- **V**ery high protein binding (mostly to TBG)
- **O**nce daily dosing

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
