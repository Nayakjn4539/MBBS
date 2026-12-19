---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Raas Drugs
up: 576
---

# Aliskiren

*(Note: While the provided sources broadly introduce the [[Renin-Angiotensin-Aldosterone System]] and mention [[Direct Renin Inhibitors]], specific pharmacological details regarding Aliskiren are drawn from outside medical knowledge to provide a complete, exam-ready response. Please independently verify this specific drug information.)*

#### Mechanism of Action
*   Acts as a **non-peptide, competitive direct renin inhibitor (DRI)**.
*   Binds directly to the catalytic site of the enzyme renin.
*   Inhibits the first and rate-limiting step of the Renin-Angiotensin-Aldosterone System (RAAS): the conversion of angiotensinogen to angiotensin I (Ang I).
*   This enzymatic blockade prevents the downstream formation of angiotensin II (Ang II) and angiotensin III (Ang III), leading to decreased vasoconstriction, reduced [[aldosterone]] secretion, and lowered [[blood pressure]].
*   Unlike ACE inhibitors or Angiotensin Receptor Blockers (ARBs), Aliskiren reduces plasma renin activity (PRA) because it directly neutralizes the enzyme's functional capacity.

> [!warning] Diagram Alert
> flowchart showing the renin-angiotensin-aldosterone system and the exact site where aliskiren blocks the conversion of angiotensinogen to angiotensin I

#### Pharmacokinetics
| Parameter | Characteristics |
| :--- | :--- |
| **Absorption** | Poor oral bioavailability (~2.5%). Absorption is significantly decreased when taken with high-fat meals. |
| **Distribution** | Widely distributed in tissues; moderate plasma protein binding. |
| **Metabolism** | Minor hepatic metabolism via the cytochrome P450 3A4 (CYP3A4) pathway. |
| **Excretion** | Primarily eliminated unchanged in the feces via the biliary system. A very small fraction is excreted in the urine. |
| **Half-life** | Long half-life (approximately 24 to 40 hours), allowing for convenient once-daily dosing. |

#### Clinical Indications
*   **Essential Hypertension**: Approved for the treatment of high blood pressure. It can be used as monotherapy or in combination with other antihypertensive agents, such as [[thiazide diuretics]] or [[calcium channel blockers]].

#### Adverse Effects
*   **[[Acute Diarrhoeal Diseases|Diarrhea]]**: The most common dose-dependent adverse effect, especially at higher therapeutic doses.
*   **[[Hyperkalemia]]**: Increased risk of elevated serum potassium, particularly when combined with other RAAS inhibitors, potassium supplements, or [[potassium-sparing diuretics]].
*   **Hypotension**: Risk of severe blood pressure drops, particularly in volume-depleted or salt-depleted patients.
*   **[[Angioedema]]**: Rare, but potentially life-threatening swelling of the face, lips, tongue, or airway.
*   **Renal impairment**: Can cause an acute deterioration of [[Renal Function Tests|renal function]] in susceptible patients, such as those with bilateral [[Renal Artery Stenosis]].

#### Contraindications & Precautions
*   **Pregnancy**: Categorized as a known teratogen. It causes fetal renal toxicity, [[oligohydramnios]], and pulmonary hypoplasia. **Absolutely contraindicated** in the second and third trimesters of pregnancy.
*   **Diabetic Patients**: Concomitant use of Aliskiren with ACE inhibitors or ARBs is strictly contraindicated in patients with [[diabetes mellitus]] due to a significantly increased risk of hyperkalemia, hypotension, and [[Acute renal failure|renal failure]].
*   **Renal Impairment**: Should be avoided in combination with other RAAS blockers in patients with moderate-to-severe kidney disease (GFR < 60 mL/min).

#### Mnemonic for Aliskiren
Remember **"ALIS"** to recall the major high-yield exam points:
*   **A**ngioedema (rare but possible) / **A**ngiotensinogen to Ang I blockade
*   **L**oose stools (Diarrhea)
*   **I**ncreased potassium (Hyperkalemia)
*   **S**top in pregnancy / **S**top in diabetics if already on ACEI/ARB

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
