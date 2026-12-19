---
status: pending
tags: []
subject: Pharmacology
topic: Antigout
up: 202
---
### Treatment Algorithms for Gout

[[Gout and Hyperuricemia|Gout]] is a metabolic disorder characterized by hyperuricemia and the deposition of monosodium urate crystals in joints and tissues. The pharmacological management of gout is strictly divided into two distinct algorithms: the management of acute inflammatory flares and the long-term management of chronic gout (urate-lowering therapy).

> [!warning] Diagram Alert
> flowchart showing the step-by-step treatment algorithm for acute gout flares versus chronic urate-lowering therapy

#### 1. Management of Acute Gout (Acute Flares)
The primary therapeutic goal during an acute attack is the prompt reduction of pain and [[inflammation]]. Drugs used here do not lower uric acid levels; their role is strictly symptomatic control.

*   **NSAIDs (Nonsteroidal Anti-inflammatory Drugs)**
    *   **First-line agents:** [[Indomethacin]] is historically considered the drug of choice (DOC) for acute flares. Naproxen is another highly effective option.
    *   **Mechanism:** Decrease the production of [[prostaglandins]] by inhibiting cyclooxygenase enzymes, thereby rapidly decreasing joint inflammation.
    *   *Clinical Pearl:* Avoid [[aspirin]], as it can cause paradoxical retention of [[Uric Acid Synthesis Inhibitors|uric acid]] at low doses and exacerbate the flare.
*   **Colchicine**
    *   **Mechanism:** Binds to tubulin and inhibits the polymerization of [[microtubules]]. This leads to the inhibition of granulocyte migration (specifically [[Leukocyte Classification#Neutrophils|neutrophils]]) and chemotaxis into the inflamed joint.
    *   **Adverse Effects:** Dose-dependent gastrointestinal toxicity (especially [[Epidemiology & control of acute diarrheal disease|diarrhea]], nausea, and vomiting).
*   **[[Glucocorticoids]]**
    *   **Agents:** Prednisone, [[Prednisolone]], or intra-articular steroid injections.
    *   **Indications:** Used when NSAIDs or colchicine are contraindicated (e.g., in patients with severe renal impairment, [[peptic ulcer disease]], or [[heart failure]]).

#### 2. Management of Chronic Gout (Urate-Lowering Therapy - ULT)
The goal of chronic therapy is to lower serum urate levels (preventing future attacks and dissolving existing tophi). 
*Important Rule:* Urate-lowering drugs should *not* be initiated during an acute flare. They should be started after the acute attack has completely resolved. When initiating ULT, temporary prophylaxis with low-dose NSAIDs or colchicine is required for 1-2 months to prevent mobilization flares.

**A. Xanthine Oxidase Inhibitors (Decreased Synthesis)**
*   **Allopurinol (DOC)**
    *   **Mechanism:** Competitively inhibits the enzyme xanthine oxidase, thereby preventing the conversion of hypoxanthine to xanthine, and xanthine to uric acid.
    *   **Adverse Effects:** Hypersensitivity reactions, notably [[Stevens-Johnson syndrome]] (SJS) associated with the HLA-B5801 allele. Can also cause xanthine stones.
    *   **Drug Interactions:** Inhibits the metabolism of mercaptopurine and [[azathioprine]] (dose reduction of these immunosuppressants is mandatory if used concurrently).
*   **Febuxostat**
    *   **Mechanism:** A highly effective, non-purine selective inhibitor of xanthine oxidase.
    *   **Indications:** Used as an alternative to Allopurinol in cases of intolerance or inadequate response. 
    *   **Adverse Effects:** Diarrhea, nausea, headache, and potential [[Alcohol Toxicity|hepatotoxicity]]. Shares the same drug interactions with mercaptopurine and azathioprine as allopurinol.

**B. Uricosuric Agents (Increased Excretion)**
*   **Agents:** Probenecid, Sulfinpyrazone.
*   **Mechanism:** Increase the renal excretion of uric acid by inhibiting its reabsorption in the [[proximal convoluted tubule]] of the [[kidney]].
*   **Contraindications:** Not effective in patients with poor [[Renal Function Tests|renal function]] and contraindicated in patients with a history of nephrolithiasis (kidney stones).

**C. Uricase Enzymes (Enhanced Metabolism)**
*   **Pegloticase**
    *   **Mechanism:** A recombinant mammalian uricase enzyme conjugated to methoxy polyethylene glycol (mPEG). Humans normally lack this enzyme. It oxidizes uric acid into the highly soluble and easily excreted compound allantoin.
    *   **Indications:** Administered via intravenous infusion strictly for severe, refractory, symptomatic chronic gout.
    *   **Adverse Effects:** Highly immunogenic; carries a high risk of infusion reactions and [[anaphylaxis]].

#### Pharmacological Summary Table

| Drug Class | Examples | Mechanism of Action | Clinical Use |
| :--- | :--- | :--- | :--- |
| **Acute Anti-inflammatory** | Indomethacin, Naproxen | Inhibit COX enzymes and prostaglandin synthesis | First-line for acute gout attacks |
| **Mitotic Inhibitor** | Colchicine | Inhibits microtubules, blocking granulocyte migration | Acute attacks & flare prophylaxis during ULT initiation |
| **Xanthine Oxidase Inhibitors** | Allopurinol, Febuxostat | Inhibit uric acid synthesis via xanthine oxidase | First-line for chronic urate-lowering therapy |
| **Uricosuric Agents** | Probenecid | Increase renal excretion of uric acid | Chronic gout (if renal function is adequate) |
| **Recombinant Uricase** | Pegloticase | Converts uric acid to soluble allantoin | Severe, refractory chronic gout |

#### Easy to Remember Mnemonics

**For Acute Gout treatment:**
*   **N**o **C**rying **P**lease
    *   **N** = NSAIDs (Indomethacin)
    *   **C** = Colchicine
    *   **P** = Prednisone/Glucocorticoids

**For Chronic Gout (Urate-Lowering Therapy):**
*   **A**lways **F**ind **P**reventive **P**ills
    *   **A** = Allopurinol (Decrease synthesis)
    *   **F** = Febuxostat (Decrease synthesis)
    *   **P** = Probenecid (Increase excretion)
    *   **P** = Pegloticase (Enhance metabolism)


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
