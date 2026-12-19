---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1513
---
# Goldblatts experimental renal hypertension models

### Goldblatt Hypertension Models

Experimental hypertension produced in animal models by constricting the renal artery is broadly referred to as **Goldblatt hypertension**, named after Harry Goldblatt who first demonstrated that renal ischemia leads to systemic hypertension. By applying clips to the renal artery, researchers can study the mechanisms of renovascular hypertension and the role of the renin-angiotensin system.

There are two classic experimental models used to understand this phenomenon: the **one-clip, two-kidney model** and the **one-clip, one-kidney model**.

> [!warning] Diagram Alert
> Flowchart illustrating the procedural differences and pathophysiological mechanisms of one-clip two-kidney vs one-clip one-kidney Goldblatt hypertension models

---

### 1. One-Clip, Two-Kidney Goldblatt Hypertension

#### Procedure
*   A constrictor (clip) is applied to **one renal artery**, while the **opposite kidney is left entirely intact**. 

#### Pathophysiology
*   **Prompt Renin Release:** The applied clip causes acute renal ischemia and a drop in perfusion pressure distal to the clip. The ischemic kidney responds by secreting large quantities of renin into the systemic circulation.
*   **[[Angiotensin|Angiotensin II]] Formation:** The high plasma-renin activity leads to the increased formation of angiotensin II.
*   **Systemic Effects:** Angiotensin II induces systemic vasoconstriction and signals the intact, nonischemic contralateral kidney to inappropriately retain salt and water, compounding the rise in [[blood pressure]].
*   **Key Finding:** The sustained systemic hypertension is characterized by **markedly elevated circulating renin levels**.

#### Clinical Correlates
*   This model perfectly mimics human **renovascular hypertension** caused by unilateral atheromatous narrowing of a single renal artery.
*   **Reversibility:** The condition can be cured either by removing the arterial constriction (the clip) or by surgically excising the ischemic kidney.

---

### 2. One-Clip, One-Kidney Goldblatt Hypertension

#### Procedure
*   **One kidney is surgically removed** (unilateral nephrectomy).
*   A constrictor clip is placed on the renal artery of the **single remaining kidney**.

#### Pathophysiology
*   **Initial Phase:** The immediate effect is a massive reduction in renal arterial pressure distal to the constrictor clip. 
*   **Systemic Pressure Rise:** Within seconds to minutes, systemic arterial pressure begins to rise, continuing to climb steadily over the next several days.
*   **Equilibrium Phase:** As the systemic arterial pressure reaches a new, highly elevated stable level, the renal arterial pressure *distal* to the constriction is forced almost entirely back to normal.
*   **Key Finding:** Unlike the two-kidney model, **plasma-renin activity is usually normal** in the one-clip, one-kidney model. While the exact explanation for the normal renin concentration is complex and considered unsettled, it is largely attributed to severe volume expansion—since the only remaining kidney has reduced excretory capacity, the body retains fluid until systemic pressure rises enough to restore perfusion.

#### Clinical Correlates
*   Despite having normal or even low plasma-renin activity, patients who fit this physiological profile still respond favorably to treatments targeting the renin-angiotensin system, such as **ACE inhibitors** or **angiotensin II receptor blockers** (e.g., [[losartan]]).

---

### Summary Comparison of Goldblatt Models

| Feature | One-Clip, Two-Kidney Model | One-Clip, One-Kidney Model |
| :--- | :--- | :--- |
| **Surgical Setup** | One renal artery clipped, contralateral kidney intact | One kidney removed, remaining renal artery clipped |
| **Renin Levels** | Markedly elevated (High renin) | Normal (or occasionally low) |
| **Primary Mechanism** | Renin-dependent (angiotensin II-mediated vasoconstriction and salt retention via the intact kidney) | Volume-dependent (inability of the single clipped kidney to excrete sufficient volume until BP rises) |
| **Clinical Counterpart** | Unilateral [[Renal Artery Stenosis]] (e.g., atherosclerosis) | Bilateral renal artery stenosis or stenosis in a patient with a solitary kidney |
| **Reversibility** | Cured by removing the clip or the ischemic kidney | Cured by removing the clip |

> ***Mnemonic:***
> * **1**-clip, **2**-kidneys = **TOO MUCH** (2) Renin.
> * **1**-clip, **1**-kidney = **NORMAL** (1 baseline) Renin.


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
