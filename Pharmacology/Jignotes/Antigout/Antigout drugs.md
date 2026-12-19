---
status: pending
tags: []
subject: Pharmacology
topic: Antigout
up: 196
---

# Antigout drugs

### Management of Acute Gout

The primary objective in the treatment of an acute gouty flare is to rapidly decrease inflammation and relieve pain. 

*   **NSAIDs (Nonsteroidal Anti-inflammatory Drugs)**
    *   **Examples:** [[Indomethacin]] and Naproxen.
    *   **Mechanism:** They act by inhibiting prostaglandin synthesis to acutely reduce pain and inflammation. Indomethacin is frequently cited as the drug of choice for acute attacks.
*   **Microtubule Inhibitors**
    *   **Example:** Colchicine.
    *   **Mechanism:** Binds to intracellular [[microtubules]] and prevents their polymerization, which effectively inhibits granulocyte migration and chemotaxis to the site of joint inflammation.
*   **Corticosteroids**
    *   **Example:** Prednisone. 
    *   **Mechanism:** Provide potent generalized anti-inflammatory effects and represent a highly viable option to acutely suppress joint inflammation.

### Management of Chronic Gout (Hyperuricemia)

The therapeutic goal in chronic management is to lower serum urate levels to prevent recurrent attacks and joint damage. 
*Crucial Clinical Note:* Urate-lowering therapy must **not** be initiated during an acute flare; it should be started after the resolution of the acute attack. When initiating these medications, it is standard practice to provide a prophylactic cover of NSAIDs or Colchicine for 1–2 months to prevent the paradoxical precipitation of an acute gouty attack.

#### 1. Xanthine Oxidase Inhibitors
These drugs decrease uric acid synthesis by specifically inhibiting the enzyme xanthine oxidase.
*   **Allopurinol:** Considered the first-line drug of choice (DOC) for chronic gout. It is a competitive inhibitor of xanthine oxidase, halting the conversion of hypoxanthine to xanthine, and xanthine to [[Uric Acid Synthesis Inhibitors|uric acid]].
*   **Oxypurinol:** The active metabolite of Allopurinol.
*   **Febuxostat:** A newer, highly effective alternative to Allopurinol. It should not be used concurrently with Allopurinol, but can be used sequentially if a patient demonstrates intolerance or nonresponsiveness.
*   **Adverse Effects:** Include the risk of [[Stevens-Johnson syndrome]] (SJS), the precipitation of acute gout, and the formation of xanthine stones. Febuxostat commonly causes diarrhea, nausea, and headache. They possess a strong potential to interact with drugs like mercaptopurine and [[azathioprine]].

#### 2. Uricosuric Agents
These agents lower serum urate by increasing the renal excretion of uric acid.
*   **Examples:** Probenecid and Sulfinpyrazone. 
*   **Clinical Note:** These drugs are exclusively used for preventing attacks and are completely ineffective (and contraindicated) during an acute gout flare.

#### 3. Recombinant Uricase Enzymes
Humans naturally lack the enzyme uricase, which is responsible for degrading uric acid.
*   **Example:** Pegloticase.
*   **Mechanism:** It is a recombinant form of uricase coupled with methoxy polyethylene glycol (mPEG) to prolong its half-life in the body. It catalyzes the oxidation of uric acid into allantoin, a highly water-soluble compound that is easily excreted by the kidneys.
*   **Indications:** strictly reserved for rare cases of refractory symptomatic gout. It is administered via intravenous infusion every 2 weeks.
*   **Adverse Effects:** Highly immunogenic; it carries a significant risk of severe infusion reactions and [[anaphylaxis]].

### Summary of Antigout Pharmacology

| Drug Class | Examples | Mechanism of Action | Clinical Phase |
| :--- | :--- | :--- | :--- |
| **NSAIDs** | Indomethacin, Naproxen | Inhibit prostaglandin synthesis | Acute Gout |
| **Microtubule Inhibitors** | Colchicine | Inhibit microtubule polymerization and granulocyte migration | Acute Gout |
| **Corticosteroids** | Prednisone | Broad anti-inflammatory effects | Acute Gout |
| **Xanthine Oxidase Inhibitors** | Allopurinol, Febuxostat | Inhibit uric acid synthesis | Chronic Gout |
| **Uricosuric Agents** | Probenecid, Sulfinpyrazone | Promote renal excretion of uric acid | Chronic Gout |
| **Recombinant Uricase** | Pegloticase | Oxidizes uric acid to allantoin | Refractory Chronic Gout |

> [!warning] Diagram Alert
> Flowchart illustrating the purine metabolism pathway showing the conversion of hypoxanthine to xanthine and uric acid, highlighting the exact site of inhibition by Xanthine Oxidase Inhibitors and the conversion of uric acid to allantoin by recombinant uricase

### High-Yield Mnemonics
*   **Acute Gout Treatment:** **"NSAIDs Can Punish"** 
    (NSAIDs, Colchicine, Prednisone)
*   **Chronic Gout Treatment:** **"All Pout For Uricase"** 
    (Allopurinol, Probenecid, Febuxostat, Uricase/Pegloticase)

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
