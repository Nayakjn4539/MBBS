---
status: pending
tags: []
subject: Pharmacology
topic: Antigout
up: 194
---

# Gout and Hyperuricemia

[[Gout and Hyperuricemia|Gout]] is a metabolic disorder characterized by the deposition of urate crystals in joints and tissues, secondary to [[Gout and Hyperuricemia\|hyperuricemia]]. Normal plasma urate concentration is approximately 0.24 mmol/L. 

### Pathophysiology of Uric Acid
[[Uric Acid Synthesis Inhibitors|Uric acid]] is the end product of purine metabolism in humans. 
*   **Filtration and Excretion:** Uric acid passes freely into the glomerular filtrate. It is extensively reabsorbed in the proximal tubule and partially secreted back into the tubule. 
*   **Net Excretion:** The net result is the renal excretion of approximately 8%–12% of filtered urate. 

> [!warning] Diagram Alert
> Flowchart of purine metabolism pathway showing the conversion of Hypoxanthine to Xanthine, and Xanthine to Uric Acid, catalyzed by the enzyme Xanthine Oxidase.

---

## 1. Treatment of Acute Gouty Flares

The primary therapeutic objective during an acute gout attack is to quickly reduce pain and [[inflammation]]. *Note:* Urate-lowering drugs should **not** be initiated during an acute flare, as rapid changes in serum urate levels can worsen the attack.

### Pharmacological Agents for Acute Gout
1.  **NSAIDs (Nonsteroidal Anti-inflammatory Drugs):**
    *   Agents such as [[Indomethacin]] and Naproxen are considered the drugs of choice for acute attacks. 
    *   They effectively and acutely reduce the pain and inflammation associated with the flare.
2.  **Colchicine:**
    *   **Mechanism of Action:** Binds to [[microtubules]], which leads to the prevention of granulocyte migration and chemotaxis into the inflamed joint. 
    *   It serves as a viable alternative to NSAIDs for acute flare management.
3.  **[[Glucocorticoids]]:**
    *   Agents like Prednisone represent another viable treatment option to acutely reduce joint pain and inflammation, particularly in patients who cannot tolerate NSAIDs or Colchicine.

> **Mnemonic:** **C**olchicine **C**uts **O**ff **L**eukocytes (Prevents granulocyte/leukocyte migration by targeting microtubules).

---

## 2. Management of Chronic Gout (Hyperuricemia)

The goal of chronic management is to lower serum urate levels to prevent recurrent gout attacks and dissolve existing tophi. The target plasma uric acid concentration is generally less than 6 mg/dL (or < 360 µmol/L).

### A. Xanthine Oxidase Inhibitors
These are the first-line agents for lowering urate levels by decreasing uric acid synthesis.
*   **Allopurinol:** 
    *   The drug of choice for most cases of chronic gout. 
    *   **Mechanism:** Specifically inhibits xanthine oxidase, stopping the conversion of hypoxanthine to xanthine, and xanthine to uric acid.
    *   **Administration:** Available for both oral and intravenous use.
    *   **Adverse Effects:** Can cause severe hypersensitivity reactions, including [[Stevens-Johnson syndrome]] (SJS). 
*   **Febuxostat:** 
    *   Considered a highly effective alternative to Allopurinol. 
    *   **Drug Interactions:** Because it inhibits xanthine oxidase, it can dangerously interact with mercaptopurine, [[azathioprine]], and theophylline. It should **not** be given to patients receiving these medications.
*   **Oxypurinol:**
    *   Can be utilized as an alternative if a patient develops SJS with Allopurinol.

### B. Uricosuric Agents
These agents lower serum urate by increasing the renal elimination of uric acid.
*   **Examples:** Probenecid and Sulfinpyrazone.
*   **Clinical Pearl:** These drugs are ineffective in the presence of renal insufficiency and should be avoided in such patients. Furthermore, they are *never* indicated for acute gout flares.

### C. Recombinant Uricase
*   **Pegloticase:**
    *   A recombinant uricase enzyme that oxidizes uric acid into allantoin, which is highly soluble and easily excreted by the [[kidney]].
    *   **Indications:** Reserved only for rare cases of refractory, symptomatic chronic gout. 
    *   **Adverse Effects:** Highly immunogenic. It carries a significant risk of severe infusion reactions, including [[anaphylaxis]]. 

---

### Summary Table: Acute vs. Chronic Gout Therapy

| Treatment Goal | Drug Class | Specific Agents | Mechanism / Clinical Notes |
| :--- | :--- | :--- | :--- |
| **Acute Flare** | NSAIDs | Indomethacin, Naproxen | Reduces inflammation and pain acutely. |
| **Acute Flare** | Microtubule Inhibitor | Colchicine | Prevents granulocyte migration. |
| **Acute Flare** | Glucocorticoids | Prednisone | Anti-inflammatory alternative for acute flares. |
| **Chronic Prevention**| Xanthine Oxidase Inhibitors| Allopurinol, Febuxostat | Inhibits UA synthesis. DOC for chronic gout. |
| **Chronic Prevention**| Uricosuric Agents | Probenecid, Sulfinpyrazone | Increases UA elimination; ineffective in renal insufficiency. |
| **Chronic Prevention**| Recombinant Uricase | Pegloticase | Oxidizes UA to allantoin; high risk of anaphylaxis. |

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
