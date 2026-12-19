---
status: pending
tags: []
subject: Pharmacology
topic: Immunosuppressants
up: 1319
---

# Calcineurin Drugs

### Calcineurin Inhibitors (CNIs)

Calcineurin Inhibitors are a major class of Immunosuppressants primarily utilized to prevent the rejection of transplanted organs. The core drugs in this class include [[Cyclosporine]] (Ciclosporin) and [[Tacrolimus]]. 

#### Mechanism of Action
The exact pathway disrupted by this class of drugs involves the suppression of Interleukin-2 (IL-2) production, which is essential for mounting a Cell-mediated immune response.

1. **Normal Immune Activation:** Activation of the T-cell receptor normally results in increased levels of intracellular [[Calcium]] ($Ca^{2+}$).
2. **Enzyme Activation:** This calcium spike activates Calcineurin, a phosphatase enzyme.
3. **Dephosphorylation:** Active Calcineurin dephosphorylates the cytoplasmic transcription factor known as NFAT (Nuclear Factor of Activated T-cells).
4. **Nuclear Translocation:** Once dephosphorylated, NFAT moves from the [[Cytoplasm]] into the [[Nucleus]].
5. **Cytokine Release:** Inside the nucleus, NFAT promotes the transcription and subsequent release of Interleukin-2 (IL-2).
6. **Drug Intervention:** By inhibiting calcineurin, these drugs halt the dephosphorylation of NFAT, thereby blocking Interleukin-2 production and halting T-cell proliferation.

> [!warning] Diagram Alert
> flowchart showing T-cell activation where increased intracellular calcium activates calcineurin, which dephosphorylates NFAT, moving it into the nucleus to release IL-2

#### Clinical Indications
* **[[Transplant Rejection]] Prophylaxis:** Commonly utilized as foundational maintenance therapy in organ transplantation.
* **Combination Regimens:** Calcineurin Inhibitors are typically prescribed alongside [[Glucocorticoids]] and [[Mycophenolate mofetil]] (MMF). They are generally *not* combined with [[Azathioprine]] in these specific maintenance protocols.

#### Pharmacokinetics and Drug Interactions
Because CNIs have a narrow therapeutic index, recognizing their drug-drug interactions is critical for exam preparations and clinical management.

| Drug | Key Pharmacokinetic Features & Interactions |
| :--- | :--- |
| **Cyclosporine** | • Extensively metabolized by hepatic [[Cytochrome P450]] enzymes, specifically **CYP3A4**, **CYP3A5**, and **CYP3A7**. <br>• Clearance is heavily accelerated by potent enzyme inducers like **[[Carbamazepine]]** and **[[Phenytoin]]**. This can lower cyclosporine to subtherapeutic levels, risking organ rejection. |
| **Tacrolimus** | • Delays the elimination of **Mycophenolate mofetil** (MMF). <br>• It achieves this by impairing the conversion of active Mycophenolic acid (MPA) into the inactive Mycophenolic acid glucuronide (MPAG). <br>• Unaffected by **[[Micafungin]]** (an echinocandin antifungal), which does not alter tacrolimus clearance. |

#### Adverse Effects and Toxicity
* **Nephrotoxicity:** A prominent class-wide side effect. The renal impairment caused by Cyclosporine is severely enhanced if administered concurrently with other nephrotoxic drugs, such as [[Aminoglycosides]], [[Vancomycin]], and [[Amphotericin B]].
* **Viral Reactivation:** The specific combination of Tacrolimus and Mycophenolate mofetil creates a profound immunosuppressive state associated with the activation of Polyoma viruses. The most notable is the **BK virus**, which can precipitate severe [[Glomerulonephritis#Interstitial Nephritis|Interstitial nephritis]] in transplant patients.
* **Gastrointestinal Toxicity:** Because Tacrolimus delays the elimination of MPA, this combination can markedly enhance GI toxicity (a known side effect of MMF).
* **Malignancy Risk:** Long-term use of calcineurin inhibitors increases the risk of malignancies. Clinical data demonstrates that transitioning renal allograft recipients to a [[Sirolimus]]-based, calcineurin inhibitor-free immunotherapy regimen can result in lower malignancy rates.

> **Mnemonic for Tacrolimus + MMF Complications:**
> **"Taco-Mac gives you a Bad Kidney"** 
> **Taco** = Tacrolimus
> **Mac** = Mycophenolate mofetil (MMF)
> **Bad Kidney** = **BK** virus activation leading to Interstitial nephritis.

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
