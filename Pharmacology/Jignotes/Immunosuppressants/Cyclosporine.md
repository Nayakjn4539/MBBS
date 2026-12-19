---
status: pending
tags: []
subject: Pharmacology
topic: Immunosuppressants
up: 1320
---

# Cyclosporine

Cyclosporine is a potent immunosuppressant agent isolated from the fungus *Tolypocladium inflatum*. It belongs to the class of calcineurin inhibitors and plays a central role in modern [[organ transplantation]] and the management of various [[autoimmune diseases]].

#### Mechanism of Action
*   **Target:** Cyclosporine acts as a selective inhibitor of calcineurin.
*   **Effect:** By inhibiting calcineurin, it disrupts T-cell activation and proliferation pathways, critically decreasing the release of cytokines such as Interleukin-2 (IL-2).
*   **Result:** It selectively alters lymphocyte function, avoiding complete suppression of both the humoral and cell-mediated arms of the immune system, thereby preventing profound immunological compromise.

> [!warning] Diagram Alert
> mechanism of action of calcineurin inhibitors blocking T cell activation and interleukin-2 release

#### Therapeutic Indications
Cyclosporine is rarely used as monotherapy due to toxicity; it is typically combined with [[glucocorticoids]] and either [[azathioprine]], [[mycophenolate mofetil]], or [[sirolimus]].

**1. Organ Transplantation**
*   Used for the prophylaxis of [[immunosuppression and rejection following Heart transplantation#Allograft Rejection|allograft rejection]] in [[kidney transplantation]], liver transplantation, and [[heart transplantation]].

**2. Autoimmune and Dermatological Disorders**
*   **FDA-Approved:** [[Psoriasis]], [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]], and [[xerophthalmia]]. 
*   **Other highly responsive conditions:** [[Atopic dermatitis]], [[alopecia areata]], [[epidermolysis bullosa acquisita]], [[pemphigus vulgaris]], [[bullous pemphigoid]], [[lichen planus]], and [[Adnexal Tumours|pyoderma gangrenosum]].

#### Pharmacokinetics (ADME)
*   **Chemical Properties:** The drug is highly lipophilic and hydrophobic, requiring formulation in castor oil or other lipid vehicles to ensure solubilization.
*   **Metabolism:** It is extensively metabolized in the liver by the [[cytochrome P450]] enzyme system, primarily CYP3A4, CYP3A5, and CYP3A7. 
*   **Dose Adjustments:** Requires adjustment in patients with hepatic dysfunction. However, no dose adjustments are typically necessary for patients on [[dialysis]] or with [[Acute renal failure|renal failure]].
*   **Therapeutic Drug Monitoring (TDM):** Mandatory for cyclosporine to maximize efficacy (prevent rejection) and minimize toxicity.

##### Formulations and Bioavailability 
*   **Intravenous (IV):** Provided in an ethanol-polyoxyethylated castor oil vehicle that must be diluted in 0.9% sodium chloride or 5% dextrose before injection. Due to a higher incidence of adverse reactions, patients are transitioned to oral formulations as soon as possible.
*   **Standard Oral Capsules:** Original soft gelatin capsules yield slow and variable absorption with 20% to 50% bioavailability.
*   **Modified Microemulsion (Neoral/Gengraf):** Provides more uniform and slightly increased bioavailability compared to the original formulation. 
*   **Clinical Pearl:** The original formulation and the modified microemulsion are **not bioequivalent** and cannot be used interchangeably without strict monitoring. Inadvertent substitution can result in graft loss or severe toxicity.

#### Adverse Effects
Cyclosporine shares several adverse effects with [[tacrolimus]] (another calcineurin inhibitor), but it also has a unique profile of side effects. 

**Adverse Effects Common to Cyclosporine and Tacrolimus:**
*   Nephrotoxicity. (Note: In renal transplantation, the initial dose is often delayed until threshold renal function is attained to avoid exacerbating nephrotoxicity).
*   Neurotoxicity.
*   Hepatotoxicity.
*   [[Cardiovascular Diseases|Hypertension]].
*   [[Hyperkalemia]].
*   [[Diabetes Mellitus|Hyperglycemia]].

**Adverse Effects Unique to Cyclosporine:**
*   [[Hirsutism]].
*   Gingival hyperplasia (Hyperplasia of gums).
*   [[Hyperlipidemia]].
*   [[Gout and Hyperuricemia|Hyperuricemia]].

> **Mnemonic for Cyclosporine's Unique Side Effects:**
> Give Cyclosporine a **HUGL**!
> **H** - Hirsutism
> **U** - Hyperuricemia (Uric acid ↑)
> **G** - Gingival hyperplasia (Gum hypertrophy)
> **L** - Hyperlipidemia (Lipids ↑)

#### Important Drug Interactions
| Interacting Drug Class | Mechanism / Outcome |
| :--- | :--- |
| **[[Amphotericin B]], [[Aminoglycosides]], [[Vancomycin]]** | Additive and severe nephrotoxicity when combined with cyclosporine. |
| **[[Caspofungin]]** | Cyclosporine slightly increases plasma levels of this antifungal. |
| **Sirolimus** | If a patient fails cyclosporine therapy due to neurotoxicity or nephrotoxicity, they may be switched to sirolimus as it lacks these specific adverse effects. Alternatively, a non-nephrotoxic regimen of mycophenolate mofetil + glucocorticoids + sirolimus may be utilized. |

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
