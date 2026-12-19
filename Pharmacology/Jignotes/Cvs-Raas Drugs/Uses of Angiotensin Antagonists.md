---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Raas Drugs
up: 574
---
# Uses of Angiotensin Antagonists

### Uses of [[Angiotensin Antagonists]] (Angiotensin Receptor Blockers / ARBs)

Angiotensin antagonists, primarily known as Angiotensin Receptor Blockers (ARBs), are a major class of cardiovascular drugs that act by competitively blocking the AT1 receptors in the [[Renin-Angiotensin-Aldosterone System]] (RAAS). Common examples include [[Losartan]], Valsartan, Telmisartan, and Candesartan. They share highly similar therapeutic indications with [[ACE Inhibitors|Angiotensin-Converting Enzyme Inhibitors]] (ACEIs) but do not cause the characteristic dry cough associated with elevated [[bradykinin]] levels. 

> [!warning] Diagram Alert
> Flowchart showing the Renin-Angiotensin-Aldosterone System (RAAS) and the specific blockade sites for ACE inhibitors versus Angiotensin Receptor Blockers on the AT1 receptor

#### 1. [[Cardiovascular Diseases|Hypertension]] (High Blood Pressure)
*   **First-Line Therapy:** ARBs are recommended as initial therapy for mild to moderate essential hypertension. 
*   **Special Populations:** They are particularly favored in hypertensive patients with compelling indications such as [[diabetes mellitus]], [[chronic kidney disease]], or left ventricular hypertrophy.
*   **Combination Therapy:** Frequently combined with [[thiazide diuretics]] (e.g., [[Hydrochlorothiazide]]) or [[Calcium Channel Blockers]] (e.g., Amlodipine) for synergistic [[blood pressure]] reduction.

#### 2. [[Heart Failure]] (Congestive Heart Failure / HFrEF)
*   **Symptom Relief and Survival:** ARBs reduce preload and afterload via vasodilation and by decreasing [[aldosterone]] secretion (which reduces sodium and water retention). This significantly reduces morbidity and mortality.
*   **Alternative to ACEIs:** Used primarily in patients who cannot tolerate ACEIs due to severe cough or [[angioedema]].
*   **ARNI Combination:** Valsartan is specifically co-crystallized with [[Sacubitril]] (a neprilysin inhibitor) to form an Angiotensin Receptor-Neprilysin Inhibitor (ARNI), which has become a cornerstone therapy for heart failure with reduced ejection fraction.

#### 3. [[Diabetic Nephropathy]] and Chronic Kidney Disease
*   **Renoprotection:** ARBs (especially Losartan and Irbesartan) are highly effective in delaying the progression of diabetic nephropathy.
*   **Reduction of Proteinuria:** By blocking [[Angiotensin|Angiotensin II]], they cause preferential dilation of the efferent arteriole in the glomerulus. This decreases intraglomerular pressure, thereby reducing [[Proteinuria\|microalbuminuria]] and [[proteinuria]].

#### 4. Post-Myocardial Infarction (Acute Coronary Syndrome)
*   **Prevention of Remodeling:** Following a myocardial infarction, the heart undergoes pathological cardiac remodeling driven by sympathetic overactivity and the RAAS. ARBs inhibit this structural change.
*   **Mortality Benefit:** Administering Valsartan or other ARBs post-MI in patients with left ventricular dysfunction significantly improves long-term survival outcomes.

#### 5. Prophylaxis of Cardiovascular Events
*   **Stroke Prevention:** Losartan has been shown to be superior to beta blockers (like Atenolol) in reducing the risk of [[Stroke and Rheumatic Heart Disease|stroke]] in patients with hypertension and left ventricular hypertrophy.
*   **High-Risk Patients:** Telmisartan is widely utilized for cardiovascular risk reduction in patients unable to take ACEIs who have established coronary artery disease or high-risk diabetes.

---

### Summary of Therapeutic Indications

| Indication | Pharmacological Rationale | Preferred/Common Agents |
| :--- | :--- | :--- |
| **Hypertension** | Decreases total peripheral resistance via vasodilation and reduces volume expansion. | Losartan, Telmisartan, Olmesartan |
| **Heart Failure** | Reduces cardiac workload (lowers preload/afterload) and prevents fibrotic changes. | Valsartan, Candesartan |
| **Diabetic Nephropathy** | Dilates efferent arteriole, lowering intraglomerular pressure and decreasing proteinuria. | Losartan, Irbesartan |
| **Post-Myocardial Infarction** | Prevents pathological cardiac remodeling and limits myocardial fibrosis. | Valsartan |

---

### 💡 Mnemonic for Uses of ARBs

Remember the acronym **CHAMP** to recall the primary uses of Angiotensin Antagonists:

*   **C** - **Congestive Heart Failure** (Improves survival, alternative to ACEis)
*   **H** - **Hypertension** (First-line, effective, well-tolerated)
*   **A** - **[[Myocardial Infarction)|Acute Myocardial Infarction]]** (Prevents cardiac remodeling)
*   **M** - **Microalbuminuria** / Diabetic Nephropathy (Renoprotective)
*   **P** - **Prophylaxis** (Reduces risk of stroke and cardiovascular events)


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
