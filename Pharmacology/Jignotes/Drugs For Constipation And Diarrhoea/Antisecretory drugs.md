---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 865
---

# Antisecretory drugs

### Antisecretory Drugs for Diarrhoea

Antisecretory drugs are pharmacological agents primarily used to treat secretory diarrhoeas by reducing the hypersecretion of fluid and electrolytes into the intestinal lumen without significantly affecting bowel motility.

#### 1. Racecadotril
[[Racecadotril]] is a widely used prodrug that is rapidly converted into its active metabolite, thiorphan.

*   **Mechanism of Action:** It acts as an enkephalinase inhibitor. By inhibiting the enzyme enkephalinase, it prevents the degradation of endogenous enkephalins in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. These enkephalins are primarily agonists at the delta opioid receptor. The enhanced action of enkephalins lowers mucosal [[Adenylyl Cyclase-cAMP System|cAMP]] levels, which subsequently decreases intestinal hypersecretion. 
*   **Key Feature:** Unlike conventional opioids, it decreases hypersecretion *without* affecting gastrointestinal motility (since motility is primarily regulated through mu opioid receptors).
*   **Indications:** Short-term treatment of acute secretory diarrhoeas. In contrast to [[loperamide]] or [[diphenoxylate]], it is **not contraindicated in children**.
*   **Pharmacokinetics:** The elimination half-life (t½) of thiorphan is approximately 3 hours.
*   **Adverse Effects:** Generally well-tolerated, but can cause mild nausea, vomiting, drowsiness, and flatulence.
*   **Dose:** 100 mg TDS (three times a day) for no more than 7 days. Pediatric dose is 1.5 mg/kg.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of Racecadotril from prodrug conversion to Enkephalinase inhibition, leading to reduced cAMP and decreased intestinal secretion

#### 2. Bismuth Subsalicylate
[[Bismuth subsalicylate]] is an agent with both antisecretory and weak antibacterial properties.

*   **Mechanism of Action:** It is thought to act by decreasing prostaglandin synthesis within the [[intestinal mucosa]], which directly reduces chloride secretion and subsequent fluid loss.
*   **Indications:** Primarily used for the prophylaxis and treatment of travellers' diarrhoea.
*   **Adverse Effects:** Can cause darkening of the tongue and black-coloured stools (often mistaken for melena).
*   **Administration:** Typically taken as an oral suspension (e.g., 60 ml every 6 hours).

#### 3. Octreotide
Octreotide is a synthetic somatostatin analogue with a potent antisecretory and antimotility profile.

*   **Mechanism of Action:** Mimics the action of [[somatostatin]] by inhibiting the release of various gastrointestinal hormones and peptides, thereby reducing intestinal fluid secretion and motility.
*   **Indications:** Highly effective for severe, refractory diarrhoea associated with [[carcinoid tumours]], VIPoma (vasoactive intestinal peptide secreting tumours), and refractory diarrhoea in patients with [[AIDS]].
*   **Pharmacokinetics:** Has a relatively long plasma half-life (90 minutes) compared to natural somatostatin.
*   **Administration:** Requires administration via subcutaneous injection.

#### 4. Anticholinergics 
Atropinic drugs are classic agents that block muscarinic receptors in the gut.

*   **Action:** Reduce overall bowel motility and gastrointestinal secretion.
*   **Clinical Utility:** They possess very poor efficacy in true secretory diarrhoeas. However, they may provide symptomatic relief in nervous/drug-induced diarrhoeas (e.g., those caused by neostigmine or [[metoclopramide]]), dysenteries, and diverticulitis.

#### 5. Opioids
While primarily known as [[antimotility drugs]], opioids like loperamide also exhibit significant antisecretory actions.

*   **Action:** Loperamide reduces intestinal secretion through specific [[opioid receptors]] in the gut wall, although it does not alter mucosal cAMP or cGMP levels. 

### Summary of Antisecretory Agents

| Drug | Primary Mechanism | Key Clinical Use | Important Note |
| :--- | :--- | :--- | :--- |
| **Racecadotril** | Enkephalinase inhibitor (lowers cAMP) | Acute secretory diarrhoeas | Safe for use in children; does not inhibit motility |
| **Bismuth subsalicylate** | Decreases prostaglandin synthesis | Travellers' diarrhoea | Causes black stools |
| **Octreotide** | Somatostatin analogue | Diarrhoea in carcinoid tumours, VIPoma, AIDS | Given via subcutaneous injection |
| **Loperamide** | Activation of gut opioid receptors | General non-infectious diarrhoea | Possesses both antimotility and antisecretory traits |

> **Mnemonic for Antisecretory Drugs:**
> **ROBA** (Think: *Robbing* the gut of excess fluid)
> **R** - Racecadotril
> **O** - Octreotide
> **B** - Bismuth subsalicylate
> **A** - Anticholinergics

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
