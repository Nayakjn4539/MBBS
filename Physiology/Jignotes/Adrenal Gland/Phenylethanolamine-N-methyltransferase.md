---
status: pending
tags: []
subject: Physiology
topic: Adrenal Gland
up: 908
---

# Phenylethanolamine-N-methyltransferase

### **Phenylethanolamine-N-methyltransferase (PNMT)**

Phenylethanolamine-N-methyltransferase (PNMT) is a critical enzyme in the catecholamine synthesis pathway. It is responsible for the final enzymatic step that generates [[epinephrine]] (adrenaline) from its precursor, [[norepinephrine]] (noradrenaline).

#### **Location and Distribution**
*   **Primary Site:** Found almost exclusively in the cytoplasm of the chromaffin cells of the [[adrenal medulla]].
*   **Secondary Site:** Present in trace, appreciable quantities in specific neurons of the brain.
*   **Absence:** It is notably *absent* in postganglionic sympathetic neurons, which is why these nerves release only norepinephrine and not epinephrine.

#### **Metabolic Pathway & Role**
PNMT catalyzes the final step in catecholamine biosynthesis:
1.  [[Tyrosine]] $\rightarrow$ DOPA *(via Tyrosine hydroxylase)*
2.  DOPA $\rightarrow$ [[Dopamine Precursor - Levodopa|Dopamine]] *(via Amino acid decarboxylase)*
3.  Dopamine $\rightarrow$ Norepinephrine *(via Dopamine $\beta$-hydroxylase)*
4.  **Norepinephrine $\rightarrow$ Epinephrine *(via PNMT)***

> [!warning] Diagram Alert
> Flowchart of the catecholamine synthesis pathway from Tyrosine to Epinephrine, highlighting the final step catalyzed by PNMT and its direct stimulation by cortisol

#### **Regulation by Cortisol (The Cortico-Medullary Link)**
The expression and activity of PNMT are strictly dependent on high levels of [[glucocorticoids]], specifically [[cortisol]]. 
*   **Vascular Anatomy Advantage:** The adrenal gland features a unique vascular arrangement. Blood from the [[adrenal cortex]] (rich in newly synthesized cortisol) percolates through cortical sinusoids directly down into the medullary plexus before draining into the central suprarenal vein. 
*   **Enzyme Induction:** This anatomical setup bathes the chromaffin cells of the adrenal medulla in extremely high concentrations of cortisol. This high local concentration induces the expression of PNMT, driving the conversion of norepinephrine into epinephrine.
*   **Experimental Evidence:** In glucocorticoid receptor-knockout mice, PNMT activity is virtually undetectable, rendering the adrenal medulla unable to synthesize epinephrine. 

#### **Physiological Significance**
Because PNMT is highly concentrated in the adrenal medulla and heavily stimulated by cortisol, it dictates the specific hormonal output of the gland during a sympathetic "fight-or-flight" response:
*   The adrenal medulla secretes a catecholamine mixture that is approximately **80–85% epinephrine** and **10–20% norepinephrine**. 
*   The adrenal medulla is effectively the body's sole source of circulating, systemic epinephrine.

| Feature | Detail |
| :--- | :--- |
| **Enzyme Name** | Phenylethanolamine-N-methyltransferase |
| **Substrate** | Norepinephrine |
| **Product** | Epinephrine |
| **Primary Location** | Adrenal medulla (chromaffin cells) |
| **Primary Inducer** | Cortisol (Glucocorticoids) |

> **Mnemonic:** 
> **PNMT** = **P**uts **N**ew **M**ethyl on **T**ransmitter (adds a methyl group to Norepinephrine to make Epinephrine).
> **C**ortisol **C**onverts! (Reminds you that **C**ortisol is required to induce this conversion).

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
